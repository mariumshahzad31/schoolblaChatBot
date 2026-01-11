@echo off
echo Starting Beacon Light Academy Chatbot Backend...
echo.
cd /d "%~dp0"
python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
pause

