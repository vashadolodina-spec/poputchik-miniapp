import hashlib
import hmac
import urllib.parse

from fastapi import HTTPException, status

from app.config import settings


def validate_telegram_init_data(init_data: str) -> dict[str, str]:
    if not settings.telegram_bot_token:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="TELEGRAM_BOT_TOKEN is not configured",
        )

    parsed = urllib.parse.parse_qsl(init_data, keep_blank_values=True)
    data_map = dict(parsed)
    received_hash = data_map.pop("hash", None)
    if not received_hash:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid initData hash")

    check_string = "\n".join(f"{k}={v}" for k, v in sorted(data_map.items()))
    secret = hmac.new(b"WebAppData", settings.telegram_bot_token.encode(), hashlib.sha256).digest()
    calculated_hash = hmac.new(secret, check_string.encode(), hashlib.sha256).hexdigest()

    if not hmac.compare_digest(calculated_hash, received_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Telegram signature")
    return data_map
