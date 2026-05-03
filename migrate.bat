@echo off
setlocal

if "%~1"=="" (
    echo Usage: migrate.bat "migration message"
    exit /b 1
)

docker compose run --rm backend alembic revision --autogenerate -m "%~1"

endlocal
