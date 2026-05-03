@echo off
setlocal

docker compose run --rm backend pytest %*

endlocal
