@echo off
REM run_demo.bat — IBM SkillsBuild AI Experiential Learning Lab (Sprint Two)
REM Launch the browser-based GUI in Demo Mode (no IBM credentials required).
REM
REM Usage:
REM   run_demo.bat              Launch GUI on http://localhost:5000
REM   run_demo.bat --port 8080  Launch on a custom port

setlocal

REM ---- Check Python ----
where python >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found on PATH.
    echo Please install Python 3.11 or later from https://www.python.org/downloads/
    echo Then re-run this script.
    pause
    exit /b 1
)

for /f "tokens=2" %%v in ('python --version 2^>^&1') do set PYVER=%%v
echo Python %PYVER% found.

REM ---- Check Flask ----
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo Flask not found. Installing dependencies...
    pip install flask>=3.0,<4
    if errorlevel 1 (
        echo ERROR: Failed to install Flask. Please run:
        echo   pip install flask
        pause
        exit /b 1
    )
)

REM ---- Parse port argument ----
set PORT=5000
:parse_args
if "%1"=="--port" (
    set PORT=%2
    shift
    shift
    goto parse_args
)

REM ---- Launch GUI ----
echo.
echo ================================================================
echo  IBM SkillsBuild AI Experiential Learning Lab — Sprint Two
echo ================================================================
echo  Mode:    Demo Replay (no IBM credentials required)
echo  Scope:   Synthetic Learner Simulation
echo  URL:     http://localhost:%PORT%
echo ================================================================
echo.

set FLASK_DEBUG=0
python src\app.py

endlocal
