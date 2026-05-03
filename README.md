# poputchik-miniapp

## Local run with Docker

1. Create `.env` from `.env.example`.
2. Start services:
   - `docker compose up --build`
3. Backend API:
   - `http://localhost:8000`
4. Frontend Mini App:
   - `http://localhost`
4. Health endpoint:
   - `http://localhost:8000/health`
5. Migrations:
   - Alembic migrations are applied automatically on backend container startup (`alembic upgrade head`).

## Migration workflow

1. Update SQLAlchemy models in `backend/app/models.py`.
2. Create a migration:
   - `alembic revision --autogenerate -m "describe change"`
3. Review the generated migration in `backend/alembic/versions/`.
4. Commit both model changes and the migration file.

## Smoke tests

Run from `backend`:

- `pytest`

## Required environment variables

- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_PAYMENT_PROVIDER_TOKEN`
- `DATABASE_URL`
- `REDIS_URL`
- `YANDEX_MAPS_API_KEY`
- `YANDEX_GPT_API_KEY`
- `YANDEX_GPT_FOLDER_ID`
- `JWT_SECRET`
- `FRONTEND_URL`
- `BOT_WEBHOOK_URL`

## Windows helper scripts

Run from project root in PowerShell or CMD:

- `.\up.bat` - build and start all services
- `.\down.bat` - stop all services
- `.\test.bat` - run backend smoke tests in Docker
- `.\migrate.bat "add new field"` - create Alembic migration
- `.\upgrade.bat` - apply migrations (`alembic upgrade head`)

## Services

- `backend` - FastAPI app
- `frontend` - React app served by nginx
- `telegram-bot` - Telegram webhook bot
- `db` - PostgreSQL 15
- `redis` - Redis 7
