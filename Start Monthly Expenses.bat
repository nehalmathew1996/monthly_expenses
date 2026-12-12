@echo off
cd /d "%~dp0"
curl.exe -s --max-time 1 http://localhost:8765/ >nul 2>&1
if not errorlevel 1 (
	start "" "http://localhost:8765/"
	exit /b
)
py app.py
