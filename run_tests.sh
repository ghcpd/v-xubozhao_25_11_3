#!/usr/bin/env bash
set -euo pipefail

if [ -f ".venv/bin/activate" ]; then
  source .venv/bin/activate
elif [ -f ".venv/Scripts/activate" ]; then
  source .venv/Scripts/activate
else
  echo "Virtual environment not found. Please run ./setup.sh first." >&2
  exit 1
fi

pytest --maxfail=1 --disable-warnings -q
