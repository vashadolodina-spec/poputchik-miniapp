import logging

import requests

from app.config import settings
from app.utils.http_client import with_retries

logger = logging.getLogger("poputchik.yandex_maps")


def _geocode(city: str) -> tuple[float, float]:
    endpoint = "https://geocode-maps.yandex.ru/1.x"
    params = {
        "apikey": settings.yandex_maps_api_key,
        "geocode": city,
        "format": "json",
        "results": 1,
    }
    response = with_retries(
        lambda: requests.get(endpoint, params=params, timeout=20),
        operation="yandex.geocode",
    )
    response.raise_for_status()
    members = response.json()["response"]["GeoObjectCollection"]["featureMember"]
    if not members:
        raise ValueError(f"City not found: {city}")
    pos = members[0]["GeoObject"]["Point"]["pos"].split(" ")
    lon, lat = float(pos[0]), float(pos[1])
    return lat, lon


def distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    # Lightweight approximate distance for drift checks.
    return ((lat2 - lat1) ** 2 + (lon2 - lon1) ** 2) ** 0.5 * 111


def nearby_places(lat: float, lon: float, category: str, limit: int = 10) -> list[dict]:
    endpoint = "https://search-maps.yandex.ru/v1/"
    text_map = {"fuel": "АЗС", "cafe": "кафе", "parking": "парковка"}
    params = {
        "apikey": settings.yandex_maps_api_key,
        "text": text_map.get(category, category),
        "lang": "ru_RU",
        "ll": f"{lon},{lat}",
        "spn": "0.2,0.2",
        "type": "biz",
        "results": limit,
    }
    response = with_retries(
        lambda: requests.get(endpoint, params=params, timeout=20),
        operation="yandex.search_places",
    )
    response.raise_for_status()
    features = response.json().get("features", [])
    return [
        {
            "name": f.get("properties", {}).get("name"),
            "address": f.get("properties", {}).get("description"),
            "coords": f.get("geometry", {}).get("coordinates"),
        }
        for f in features
    ]


def city_coords(city: str) -> tuple[float, float]:
    return _geocode(city)
