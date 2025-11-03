#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN=${PYTHON:-python3}

if [ ! -d ".venv" ]; then
  echo "Creating virtual environment with ${PYTHON_BIN}"
  "${PYTHON_BIN}" -m venv .venv
fi

if [ -f ".venv/bin/activate" ]; then
  # POSIX shells / WSL / macOS / Linux
  source .venv/bin/activate
else
  # Windows Git Bash / Cygwin
  source .venv/Scripts/activate
fi

python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt

echo "Environment ready. Installed package set:"
pip list
