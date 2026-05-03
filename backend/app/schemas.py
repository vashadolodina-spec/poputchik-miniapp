from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class TelegramAuthRequest(BaseModel):
    init_data: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: "UserOut"


class UserBase(BaseModel):
    telegram_id: int
    first_name: str | None = None
    username: str | None = None


class UserCreate(UserBase):
    pass


class UserOut(UserBase):
    id: int
    is_premium: bool
    premium_type: str | None
    premium_expires_at: datetime | None
    trial_routes_used: int
    coins: int
    created_at: datetime

    class Config:
        from_attributes = True


class UserMeOut(UserOut):
    remaining_trial_routes: int


class CoinsOut(BaseModel):
    coins: int
    exchange_rate: int = 500


class RedeemCoinsRequest(BaseModel):
    months: int = 1


class RouteOption(BaseModel):
    total_time_hours: float
    stops: list[dict[str, Any]]


class RouteGenerateRequest(BaseModel):
    from_city: str
    to_city: str
    prompt: str


class RouteGenerateResponse(BaseModel):
    fast: RouteOption
    rich: RouteOption
    gastro: RouteOption


class RouteCreate(BaseModel):
    user_id: int
    from_city: str
    to_city: str
    variant: str
    timeline: list[dict[str, Any]] | dict[str, Any]
    hotels: list[dict[str, Any]] | dict[str, Any]


class RouteOut(BaseModel):
    id: int
    user_id: int
    from_city: str
    to_city: str
    variant: str
    timeline: list[dict[str, Any]] | dict[str, Any]
    hotels: list[dict[str, Any]] | dict[str, Any]
    current_location_index: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class ActivateRouteRequest(BaseModel):
    variant: str
    timeline: list[dict[str, Any]]
    hotels: list[dict[str, Any]]


class RouteLocationRequest(BaseModel):
    lat: float
    lon: float


class ArrivedRequest(BaseModel):
    place_name: str
    city: str


class ContinueResponse(BaseModel):
    options: list[str]


class NearbyPlacesResponse(BaseModel):
    places: list[dict[str, Any]]


class FamilyGroupCreate(BaseModel):
    member_telegram_ids: list[int] = Field(default_factory=list, max_length=3)


class FamilyInviteOut(BaseModel):
    invite_code: str


class FamilyJoinRequest(BaseModel):
    invite_code: str


class FamilyGroupOut(BaseModel):
    id: int
    owner_telegram_id: int
    member_ids: list[int]
    invite_code: str
    active_route_id: int | None
    created_at: datetime

    class Config:
        from_attributes = True


class SubscriptionCreateInvoiceRequest(BaseModel):
    plan: str


class SubscriptionCreateInvoiceResponse(BaseModel):
    invoice_url: str
    plan: str
    amount_stars: int


class TelegramPaymentWebhookRequest(BaseModel):
    payment_id: str
    telegram_id: int
    plan: str
    amount: int
    status: str = "paid"


class SubscriptionOut(BaseModel):
    id: int
    user_id: int
    payment_id: str
    amount: int
    status: str
    expires_at: datetime

    class Config:
        from_attributes = True
