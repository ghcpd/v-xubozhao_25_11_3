#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${VENV_DIR:-$ROOT_DIR/.venv}"
PYTHON_BIN="${PYTHON:-python3}"

if [ ! -d "$VENV_DIR" ]; then
  echo "[setup] Creating virtual environment at $VENV_DIR"
  "$PYTHON_BIN" -m venv "$VENV_DIR"
else
  echo "[setup] Reusing existing virtual environment at $VENV_DIR"
fi

if [ -f "$VENV_DIR/Scripts/activate" ]; then
  # Windows virtual environment layout
  # shellcheck disable=SC1091
  source "$VENV_DIR/Scripts/activate"
else
  # POSIX virtual environment layout
  # shellcheck disable=SC1091
  source "$VENV_DIR/bin/activate"
fi

echo "[setup] Upgrading pip"
pip install --upgrade pip

echo "[setup] Installing project requirements"
pip install -r "$ROOT_DIR/requirements.txt"

echo "[setup] Environment is ready"
