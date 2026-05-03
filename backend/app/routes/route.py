import json

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps.auth import get_current_user
from app.models import Route, User, VisitedPlace
from app.redis_client import redis_client
from app.schemas import (
    ActivateRouteRequest,
    ArrivedRequest,
    ContinueResponse,
    RouteGenerateRequest,
    RouteGenerateResponse,
    RouteLocationRequest,
    RouteOut,
)
from app.services.subscription_logic import ensure_can_generate_route, has_active_premium
from app.services.yandex_gpt import generate_facts, generate_route_variants
from app.services.yandex_maps import city_coords, distance_km

router = APIRouter(prefix="/api/routes", tags=["routes"])


@router.post("/generate", response_model=RouteGenerateResponse)
def generate_route(
    payload: RouteGenerateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> RouteGenerateResponse:
    try:
        ensure_can_generate_route(current_user)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    prompt = (
        f"Маршрут {payload.from_city} -> {payload.to_city}. "
        f"Запрос пользователя: {payload.prompt}. Верни варианты fast/rich/gastro."
    )
    variants = generate_route_variants(prompt)
    if not has_active_premium(current_user):
        current_user.trial_routes_used += 1
        db.add(current_user)
        db.commit()
    return RouteGenerateResponse(**variants)


@router.post("/{route_id}/activate", response_model=RouteOut)
def activate_route(
    route_id: int,
    payload: ActivateRouteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Route:
    route = db.query(Route).filter(Route.id == route_id, Route.user_id == current_user.id).first()
    if not route:
        route = Route(
            id=route_id,
            user_id=current_user.id,
            from_city="custom",
            to_city="custom",
            variant=payload.variant,
            timeline=payload.timeline,
            hotels=payload.hotels,
            is_active=True,
        )
        db.add(route)
    else:
        route.variant = payload.variant
        route.timeline = payload.timeline
        route.hotels = payload.hotels
        route.is_active = True
        db.add(route)

    redis_client.setex(f"route:active:{current_user.id}", 60 * 60 * 24, json.dumps(payload.model_dump()))
    db.commit()
    db.refresh(route)
    return route


@router.get("/active/{user_id}", response_model=RouteOut)
def get_active_route(user_id: int, db: Session = Depends(get_db)) -> Route:
    route = db.query(Route).filter(Route.user_id == user_id, Route.is_active.is_(True)).first()
    if not route:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Active route not found")
    return route


@router.post("/{route_id}/location")
def update_route_location(
    route_id: int,
    payload: RouteLocationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    route = db.query(Route).filter(Route.id == route_id, Route.user_id == current_user.id).first()
    if not route:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Route not found")
    lat_expected, lon_expected = city_coords(route.to_city)
    drift = distance_km(payload.lat, payload.lon, lat_expected, lon_expected)
    return {"status": "ok", "drift_km": round(drift, 2), "needs_rebuild": drift > 2}


@router.post("/{route_id}/arrived")
def arrived(
    route_id: int,
    payload: ArrivedRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    route = db.query(Route).filter(Route.id == route_id, Route.user_id == current_user.id).first()
    if not route:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Route not found")

    place = VisitedPlace(user_id=current_user.id, place_name=payload.place_name, city=payload.city)
    current_user.coins += 5
    db.add(place)
    db.add(current_user)
    db.commit()
    facts = generate_facts(payload.place_name)
    return {"status": "ok", "coins": current_user.coins, "facts": facts}


@router.post("/{route_id}/continue", response_model=ContinueResponse)
def continue_route(route_id: int, current_user: User = Depends(get_current_user)) -> ContinueResponse:
    _ = route_id
    _ = current_user
    return ContinueResponse(
        options=[
            "Продолжить по текущему плану",
            "Добавить гастро-точку рядом",
            "Сократить маршрут и прибыть быстрее",
        ]
    )


@router.get("/my", response_model=list[RouteOut])
def list_my_routes(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[Route]:
    return db.query(Route).filter(Route.user_id == current_user.id).order_by(Route.created_at.desc()).all()
