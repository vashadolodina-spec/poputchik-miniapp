from datetime import datetime, timedelta

from app.models import User

INDIVIDUAL_STARS = 349
FAMILY_STARS = 649
COINS_PER_MONTH = 500


def has_active_premium(user: User) -> bool:
    return bool(user.is_premium and user.premium_expires_at and user.premium_expires_at > datetime.utcnow())


def remaining_trial_routes(user: User) -> int:
    return max(0, 2 - user.trial_routes_used)


def ensure_can_generate_route(user: User) -> None:
    if not has_active_premium(user) and user.trial_routes_used >= 2:
        raise ValueError("Trial limit reached. Buy subscription to continue.")


def apply_paid_subscription(user: User, premium_type: str) -> None:
    now = datetime.utcnow()
    base_time = user.premium_expires_at if user.premium_expires_at and user.premium_expires_at > now else now
    user.is_premium = True
    user.premium_type = premium_type
    user.premium_expires_at = base_time + timedelta(days=30)


def redeem_coins_for_month(user: User) -> None:
    if user.coins < COINS_PER_MONTH:
        raise ValueError("Not enough coins")
    user.coins -= COINS_PER_MONTH
    apply_paid_subscription(user, "individual")
