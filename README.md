# Master Mariner Assessment & Interview Simulator

Production-grade hybrid assessment & executive interview simulator built for a **Container Ship Master (14 years in command)** preparing for:
1. **Seagull CES v6.x** (Management Level · Deck · Container Ship)
2. **Predictive Index — PLI (PI Learning Indicator)** (50 Qs / 12 min) + **PI Behavioral Assessment** (4-Factor ABCD)
3. **Marine Superintendent Interview** — 300-Scenario Bank, Global Company Playbooks (Maersk, Eastern Pacific, MSC, Asian Ship Manager, European Owner), EN/RU AI Role-Play & **203 STAR Command Stories**

---

## Hybrid Architecture & Google AI Studio Ready
- **Backend:** FastAPI + Async SQLite (`aiosqlite`)
- **Frontend:** Dark-mode Maritime Command Bridge HUD (Mobile Phone + Desktop responsive, animated bridge radar, 3D flip flashcards, `Ctrl+K` Quick Reference Palette, Web Audio cues)
- **Offline-First Core (`0 API Tokens`):**
  - **75** Seagull CES v6.x questions (including 10 maritime SVG diagrams) + SM-2 spaced repetition
  - **70** PLI / PI Cognitive questions (Numerical, Verbal, and 25 SVG visual matrices)
  - **300** Marine Superintendent scenarios across 10 Master duty domains
  - **203** Saved STAR Command Stories
- **Google AI Studio Free API Protection:**
  - Single-call batch generation (15–20 structured JSON questions) + deduplication engine
  - Exponential backoff retries for `429 Resource Exhausted` + live daily API request counter
  - **In-App Key Setup:** Click the `API Today: 0/250` pill in the top bar to paste your free key from [Google AI Studio](https://aistudio.google.com/apikey) directly in the browser!

---

## Quick Start

### Option A: One-Command Local Run
- **Windows:** Double-click `start.bat` (or run `.\start.bat`)
- **Linux / macOS / Google Cloud Shell / Project IDX:**
  ```bash
  chmod +x start.sh && ./start.sh
  ```
Open **http://127.0.0.1:8000**.

### Option B: Google Cloud Run / Container Deployment (from AI Studio / Cloud Shell)
```bash
gcloud run deploy mariner-simulator \
  --source . \
  --port 8080 \
  --set-env-vars GEMINI_API_KEY=YOUR_GOOGLE_AI_STUDIO_KEY,GEMINI_MODEL=gemini-3.8-flash \
  --allow-unauthenticated
```

### Verification Tests
```bash
pytest -v tests/verify_app.py
```
