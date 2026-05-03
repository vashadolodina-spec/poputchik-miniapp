from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps.auth import get_current_user
from app.models import Subscription, User
from app.schemas import (
    SubscriptionCreateInvoiceRequest,
    SubscriptionCreateInvoiceResponse,
    SubscriptionOut,
    TelegramPaymentWebhookRequest,
)
from app.services.subscription_logic import INDIVIDUAL_STARS, FAMILY_STARS, apply_paid_subscription
from app.services.telegram_payment import create_telegram_invoice_link

router = APIRouter(prefix="/api/subscription", tags=["subscription"])


@router.post("/create-invoice", response_model=SubscriptionCreateInvoiceResponse)
def create_invoice(
    payload: SubscriptionCreateInvoiceRequest,
    current_user: User = Depends(get_current_user),
) -> SubscriptionCreateInvoiceResponse:
    if payload.plan not in {"individual", "family"}:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid plan")

    amount = INDIVIDUAL_STARS if payload.plan == "individual" else FAMILY_STARS
    invoice_url = create_telegram_invoice_link(
        title=f"Poputchik {payload.plan.title()} Premium",
        description=f"{payload.plan.title()} premium subscription for 1 month",
        payload=f"{current_user.telegram_id}:{payload.plan}",
        amount_stars=amount,
    )
    return SubscriptionCreateInvoiceResponse(invoice_url=invoice_url, plan=payload.plan, amount_stars=amount)


@router.post("/webhook/telegram-payment", response_model=SubscriptionOut)
def telegram_payment_webhook(
    payload: TelegramPaymentWebhookRequest,
    db: Session = Depends(get_db),
) -> Subscription:
    user = db.query(User).filter(User.telegram_id == payload.telegram_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if payload.plan not in {"individual", "family"}:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid plan")

    existing = db.query(Subscription).filter(Subscription.payment_id == payload.payment_id).first()
    if existing:
        return existing

    apply_paid_subscription(user, payload.plan)
    subscription = Subscription(
        user_id=user.id,
        payment_id=payload.payment_id,
        amount=payload.amount,
        status=payload.status,
        expires_at=user.premium_expires_at,
    )
    db.add(subscription)
    db.add(user)
    db.commit()
    db.refresh(subscription)
    return subscription
