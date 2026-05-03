from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps.auth import get_current_user
from app.models import User
from app.schemas import CoinsOut, RedeemCoinsRequest, UserMeOut
from app.services.subscription_logic import (
    COINS_PER_MONTH,
    redeem_coins_for_month,
    remaining_trial_routes,
)

router = APIRouter(prefix="/api/user", tags=["user"])


@router.get("/me", response_model=UserMeOut)
def get_me(current_user: User = Depends(get_current_user)) -> UserMeOut:
    return UserMeOut(
        **{
            **current_user.__dict__,
            "remaining_trial_routes": remaining_trial_routes(current_user),
        }
    )


@router.get("/coins", response_model=CoinsOut)
def get_coins(current_user: User = Depends(get_current_user)) -> CoinsOut:
    return CoinsOut(coins=current_user.coins, exchange_rate=COINS_PER_MONTH)


@router.post("/redeem-coins", response_model=UserMeOut)
def redeem_coins(
    payload: RedeemCoinsRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> UserMeOut:
    if payload.months != 1:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only 1 month redeem supported")

    try:
        redeem_coins_for_month(current_user)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    # If premium was expired, normalize from now.
    if current_user.premium_expires_at and current_user.premium_expires_at < datetime.utcnow():
        current_user.premium_expires_at = datetime.utcnow()

    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    return UserMeOut(
        **{
            **current_user.__dict__,
            "remaining_trial_routes": remaining_trial_routes(current_user),
        }
    )
