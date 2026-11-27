@echo off
title LegalLens AI Launcher
echo ========================================================
echo   Starting LegalLens AI - Legal Document Assistant
echo ========================================================
echo.

cd /d "%~dp0"

echo [1/2] Checking local Ollama AI daemon...
curl.exe -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo Starting Ollama in the background...
    start "" "ollama.exe" serve
    timeout /t 3 /nobreak >nul
) else (
    echo Ollama is already active!
)

echo.
echo [2/2] Launching Streamlit Web App...
echo App will open in your browser at http://localhost:8501
echo.
.venv\Scripts\streamlit.exe run app.py

pause
