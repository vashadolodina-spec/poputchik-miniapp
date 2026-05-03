from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps.auth import get_current_user
from app.models import User
from app.models import VisitedPlace
from app.schemas import NearbyPlacesResponse
from app.services.yandex_maps import nearby_places

router = APIRouter(prefix="/api/places", tags=["places"])


@router.get("/nearby", response_model=NearbyPlacesResponse)
def get_nearby_places(
    lat: float = Query(...),
    lon: float = Query(...),
    category: str = Query(..., pattern="^(fuel|cafe|parking)$"),
    current_user: User = Depends(get_current_user),
) -> NearbyPlacesResponse:
    _ = current_user
    return NearbyPlacesResponse(places=nearby_places(lat=lat, lon=lon, category=category))


@router.get("/visited")
def list_visited_places(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict]:
    places = db.query(VisitedPlace).filter(VisitedPlace.user_id == current_user.id).all()
    return [
        {"place_name": p.place_name, "city": p.city, "visited_at": p.visited_at.isoformat()}
        for p in places
    ]
