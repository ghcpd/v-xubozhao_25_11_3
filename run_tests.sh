#!/usr/bin/env bash
set -euo pipefail

if [[ -f ".venv/Scripts/activate" ]]; then
  source .venv/Scripts/activate
elif [[ -f ".venv/bin/activate" ]]; then
  source .venv/bin/activate
else
  echo "Virtual environment not found. Run ./setup.sh first." >&2
  exit 1
fi

python -m unittest discover -s tests -v "$@"
