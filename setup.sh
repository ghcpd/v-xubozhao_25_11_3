#!/usr/bin/env bash
set -e
python -m venv venv
if [ -f "venv/Scripts/activate" ]; then
	source venv/Scripts/activate
elif [ -f "venv/bin/activate" ]; then
	source venv/bin/activate
else
	echo "Could not find venv activation script."
	exit 1
fi
pip install --upgrade pip
pip install -r requirements.txt
