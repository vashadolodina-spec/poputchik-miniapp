@echo off
setlocal

docker compose run --rm backend alembic upgrade head

endlocal
