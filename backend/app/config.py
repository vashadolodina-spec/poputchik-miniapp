from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Poputchik Miniapp API"
    debug: bool = True
    database_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/poputchik"
    redis_url: str = "redis://redis:6379/0"
    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24 * 30
    telegram_bot_token: str = ""
    telegram_payment_provider_token: str = ""
    telegram_bot_api: str = "https://api.telegram.org"
    yandex_maps_api_key: str = ""
    yandex_gpt_api_key: str = ""
    yandex_gpt_folder_id: str = ""
    frontend_url: str = "https://example.com"
    bot_webhook_url: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
