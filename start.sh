#!/usr/bin/env bash
set -e

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

.venv/bin/pip install -q -r requirements.txt

if [ ! -f ".env" ] && [ -f ".env.example" ]; then
  cp .env.example .env
  echo "Created .env from .env.example. Add your GEMINI_API_KEY in .env or via the top-bar API pill in the UI."
fi

echo "Starting Master Mariner Simulator on http://127.0.0.1:${PORT:-8000} ..."
exec .venv/bin/python run.py
