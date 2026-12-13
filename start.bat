@echo off
if not exist ".venv" (
    python -m venv .venv
)
call .venv\Scripts\pip install -q -r requirements.txt
if not exist ".env" if exist ".env.example" (
    copy .env.example .env >nul
    echo Created .env from .env.example. Add your GEMINI_API_KEY in .env or via the UI top bar.
)
echo Starting Master Mariner Simulator on http://127.0.0.1:8000 ...
.venv\Scripts\python.exe run.py
