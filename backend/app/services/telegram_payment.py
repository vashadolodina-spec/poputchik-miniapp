import logging

import requests

from app.config import settings
from app.utils.http_client import with_retries

logger = logging.getLogger("poputchik.telegram_payment")


def create_telegram_invoice_link(
    title: str,
    description: str,
    payload: str,
    amount_stars: int,
) -> str:
    url = f"{settings.telegram_bot_api}/bot{settings.telegram_bot_token}/createInvoiceLink"
    body = {
        "title": title,
        "description": description,
        "payload": payload,
        "provider_token": settings.telegram_payment_provider_token,
        "currency": "XTR",
        "prices": [{"label": title, "amount": amount_stars}],
    }
    response = with_retries(
        lambda: requests.post(url, json=body, timeout=20),
        operation="telegram.createInvoiceLink",
    )
    response.raise_for_status()
    data = response.json()
    if not data.get("ok"):
        logger.error("Telegram invoice response not ok", extra={"response": data})
        raise ValueError(f"Telegram invoice error: {data}")
    return data["result"]
