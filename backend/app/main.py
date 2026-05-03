import logging

from fastapi import FastAPI

from app.config import settings
from app.database import check_database_connection
from app.redis_client import redis_client
from app.routes.auth import router as auth_router
from app.routes.family import router as family_router
from app.routes.places import router as places_router
from app.routes.route import router as route_router
from app.routes.subscription import router as subscription_router
from app.routes.tracking import router as tracking_router
from app.routes.tracking import ws_router as tracking_ws_router
from app.routes.user import router as user_router
from app.routes.webhook import router as webhook_router

app = FastAPI(title=settings.app_name, debug=settings.debug)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)


@app.get("/health")
def health() -> dict[str, str | bool]:
    db_ok = check_database_connection()
    redis_ok = False
    try:
        redis_ok = bool(redis_client.ping())
    except Exception:
        redis_ok = False
    status_value = "ok" if db_ok and redis_ok else "degraded"
    return {"status": status_value, "database": db_ok, "redis": redis_ok}


app.include_router(auth_router)
app.include_router(user_router)
app.include_router(route_router)
app.include_router(family_router)
app.include_router(tracking_router)
app.include_router(tracking_ws_router)
app.include_router(subscription_router)
app.include_router(webhook_router)
app.include_router(places_router)
