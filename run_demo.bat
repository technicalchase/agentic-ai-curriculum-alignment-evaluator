@echo off
REM run_demo.bat — IBM SkillsBuild AI Experiential Learning Lab (Sprint Two)
REM Launch the browser-based GUI in Demo Mode (no IBM credentials required).
REM
REM Usage:
REM   run_demo.bat              Launch GUI on http://localhost:5000
REM   run_demo.bat --port 8080  Launch on a custom port

setlocal

REM ---- Prefer venv Python if present, fall back to system Python ----
set PYTHON=
if exist ".venv\Scripts\python.exe" (
    set PYTHON=.venv\Scripts\python.exe
    echo Using virtual environment: .venv\Scripts\python.exe
) else (
    where python >nul 2>&1
    if errorlevel 1 (
        echo ERROR: Python not found on PATH and no .venv found.
        echo Please run:  python -m venv .venv
        echo              .venv\Scripts\python.exe -m pip install -r requirements.txt
        pause
        exit /b 1
    )
    set PYTHON=python
)

for /f "tokens=2" %%v in ('%PYTHON% --version 2^>^&1') do set PYVER=%%v
echo Python %PYVER% found.

REM ---- Check Flask ----
%PYTHON% -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo Flask not found. Installing dependencies from requirements.txt...
    %PYTHON% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies. Please run:
        echo   %PYTHON% -m pip install -r requirements.txt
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
set PORT=%PORT%
%PYTHON% src\app.py

endlocal
