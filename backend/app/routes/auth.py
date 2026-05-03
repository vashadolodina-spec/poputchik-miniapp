import json

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import TelegramAuthRequest, TokenResponse, UserOut
from app.security.jwt import create_access_token
from app.security.telegram_auth import validate_telegram_init_data
from app.services.subscription_logic import remaining_trial_routes

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/telegram", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def telegram_login(payload: TelegramAuthRequest, db: Session = Depends(get_db)) -> TokenResponse:
    data_map = validate_telegram_init_data(payload.init_data)
    user_json = data_map.get("user", "{}")
    user_data = json.loads(user_json)

    telegram_id = int(user_data["id"])
    user = db.query(User).filter(User.telegram_id == telegram_id).first()
    if not user:
        user = User(
            telegram_id=telegram_id,
            first_name=user_data.get("first_name"),
            username=user_data.get("username"),
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    token = create_access_token(str(user.telegram_id))
    user_out = UserOut.model_validate(user)
    _ = remaining_trial_routes(user)
    return TokenResponse(access_token=token, user=user_out)
