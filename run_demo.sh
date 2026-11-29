#!/usr/bin/env bash
# run_demo.sh — IBM SkillsBuild AI Experiential Learning Lab (Sprint Two)
# Launch the browser-based GUI in Demo Mode (no IBM credentials required).
#
# Usage:
#   ./run_demo.sh              Launch GUI on http://localhost:5000
#   ./run_demo.sh --port 8080  Launch on a custom port

set -e

PORT=5000

# Parse arguments
while [[ $# -gt 0 ]]; do
    case "$1" in
        --port)
            PORT="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

# ---- Check Python ----
if ! command -v python3 &>/dev/null && ! command -v python &>/dev/null; then
    echo "ERROR: Python not found."
    echo "Please install Python 3.11 or later from https://www.python.org/downloads/"
    exit 1
fi

PYTHON=$(command -v python3 2>/dev/null || command -v python)
PYVER=$($PYTHON --version 2>&1 | awk '{print $2}')
echo "Python $PYVER found."

# ---- Check Flask ----
if ! $PYTHON -c "import flask" &>/dev/null; then
    echo "Flask not found. Installing..."
    pip install "flask>=3.0,<4"
fi

# ---- Launch GUI ----
echo ""
echo "================================================================"
echo " IBM SkillsBuild AI Experiential Learning Lab — Sprint Two"
echo "================================================================"
echo " Mode:    Demo Replay (no IBM credentials required)"
echo " Scope:   Synthetic Learner Simulation"
echo " URL:     http://localhost:${PORT}"
echo "================================================================"
echo ""

FLASK_DEBUG=0 PORT=$PORT $PYTHON src/app.py
