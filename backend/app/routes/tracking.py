import json
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, WebSocket, WebSocketDisconnect, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps.auth import get_current_user
from app.models import FamilyGroup, TrackingSession
from app.redis_client import redis_client
from app.services.yandex_maps import distance_km

router = APIRouter(prefix="/api/family", tags=["tracking"])
ws_router = APIRouter(prefix="/ws", tags=["tracking-ws"])
active_connections: dict[int, list[WebSocket]] = {}


async def _tracking_ws_handler(websocket: WebSocket, group_id: int, user_id: int):
    await websocket.accept()
    active_connections.setdefault(group_id, []).append(websocket)
    try:
        while True:
            payload = await websocket.receive_json()
            lat, lon = payload.get("lat"), payload.get("lon")
            key = f"tracking:{group_id}:{user_id}"
            packet = {
                "user_id": user_id,
                "lat": lat,
                "lon": lon,
                "last_update": datetime.utcnow().isoformat(),
            }
            redis_client.setex(key, 60 * 60, json.dumps(packet))
            for conn in active_connections.get(group_id, []):
                await conn.send_json(packet)

            latest_points: list[dict] = []
            for tracking_key in redis_client.scan_iter(match=f"tracking:{group_id}:*"):
                raw = redis_client.get(tracking_key)
                if not raw:
                    continue
                latest_points.append(json.loads(raw))

            if len(latest_points) >= 2:
                base = latest_points[0]
                for point in latest_points[1:]:
                    drift = distance_km(base["lat"], base["lon"], point["lat"], point["lon"])
                    if drift > 2:
                        alert = {
                            "type": "alert",
                            "message": "Участники разъехались более чем на 2 км",
                            "drift_km": round(drift, 2),
                        }
                        for conn in active_connections.get(group_id, []):
                            await conn.send_json(alert)
                        break
    except WebSocketDisconnect:
        active_connections[group_id] = [conn for conn in active_connections.get(group_id, []) if conn != websocket]


@router.websocket("/tracking/{group_id}")
async def tracking_ws_api(websocket: WebSocket, group_id: int, user_id: int):
    await _tracking_ws_handler(websocket, group_id, user_id)


@ws_router.websocket("/tracking/{group_id}")
async def tracking_ws_legacy(websocket: WebSocket, group_id: int, user_id: int):
    await _tracking_ws_handler(websocket, group_id, user_id)


@router.get("/tracking")
def get_tracking_state(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    group = db.query(FamilyGroup).filter(FamilyGroup.owner_telegram_id == current_user.telegram_id).first()
    if not group:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Family group not found")

    members = [group.owner_telegram_id, *group.member_ids]
    result = []
    for telegram_id in members:
        key = f"tracking:{group.id}:{telegram_id}"
        raw = redis_client.get(key)
        if not raw:
            continue
        payload = json.loads(raw)
        result.append(payload)
    return {"group_id": group.id, "members": result}


@router.post("/tracking/session")
def persist_tracking_session(
    group_id: int,
    lat: float,
    lon: float,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    session = TrackingSession(
        group_id=group_id,
        user_telegram_id=current_user.telegram_id,
        last_lat=lat,
        last_lon=lon,
    )
    db.add(session)
    db.commit()
    return {"status": "saved"}
