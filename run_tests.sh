#!/usr/bin/env bash
set -e
if [ -f "venv/Scripts/activate" ]; then
	source venv/Scripts/activate
elif [ -f "venv/bin/activate" ]; then
	source venv/bin/activate
else
	echo "Could not find venv activation script."
	exit 1
fi
pytest -v
