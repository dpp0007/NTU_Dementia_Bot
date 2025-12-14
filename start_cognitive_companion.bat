@echo off
echo ========================================
echo   Cognitive Companion Startup Script
echo ========================================
echo.

echo Starting Session API...
cd backend
start "Session API" cmd /k "python simple_session_api.py"

echo Waiting for API to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend...
cd ..\frontend
start "Frontend" cmd /k "pnpm run dev"

echo.
echo ========================================
echo   System Starting Up...
echo ========================================
echo.
echo Session API:  http://localhost:8001
echo Frontend:     http://localhost:3000
echo API Docs:     http://localhost:8001/docs
echo.
echo Press any key to start the LiveKit Agent...
pause > nul

echo Starting LiveKit Agent...
cd ..\backend
echo.
echo ========================================
echo   All Services Started!
echo ========================================
echo.
echo You can now:
echo 1. Open http://localhost:3000 in your browser
echo 2. Start a voice session
echo 3. Watch real-time progress updates
echo.
uv run python src/agent.py dev