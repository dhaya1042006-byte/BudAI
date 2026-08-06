@echo off
title BudAI Desktop Launcher
echo ===================================================
echo             🤖 STARTING BUDAI ASSISTANT
echo ===================================================
echo.

cd /d "%~dp0"

echo [1/3] Starting Backend Server (Port 3001)...
start "BudAI Backend" /min cmd /c "npm run dev:backend"

echo [2/3] Starting Web Dashboard (Port 5173)...
start "BudAI Web UI" /min cmd /c "npm run dev"

echo [3/3] Starting Voice Assistant (Hey Jarvis)...
start "BudAI Voice Assistant" cmd /c "npm run dev:voice"

echo.
echo ===================================================
echo  ✅ BudAI is running!
echo  - Web Interface: http://localhost:5173
echo  - Voice Wake Word: Say "Hey Jarvis"
echo ===================================================
echo.
timeout /t 5
