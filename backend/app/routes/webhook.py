from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.routes.subscription import telegram_payment_webhook
from app.schemas import SubscriptionOut, TelegramPaymentWebhookRequest

router = APIRouter(prefix="/api/webhook", tags=["webhook"])


@router.post("/telegram-payment", response_model=SubscriptionOut)
def telegram_payment(payload: TelegramPaymentWebhookRequest, db: Session = Depends(get_db)):
    return telegram_payment_webhook(payload=payload, db=db)
