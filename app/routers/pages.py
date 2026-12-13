"""HTML page routes and dashboard telemetry API."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.config import BASE_DIR, get_settings
from app.database import get_db, get_today_usage, utc_now_iso
from app.models import CES_CATEGORIES, COMPANY_PROFILES
from app.services.pi_behavioral import PI_ADJECTIVES
from app.services.seed_interview_scenarios import INTERVIEW_DOMAINS

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

router = APIRouter(tags=["Pages & Telemetry"])


@router.get("/api/usage")
async def api_usage_status():
    settings = get_settings()
    async with get_db() as db:
        usage = await get_today_usage(db)
    return {
        **usage,
        "daily_limit": settings.daily_api_limit,
        "api_configured": settings.has_valid_api_key,
        "model": settings.gemini_model,
    }


class ApiKeyConfigRequest(BaseModel):
    gemini_api_key: str
    gemini_model: Optional[str] = None


@router.post("/api/settings/api-key")
async def save_api_key_config(payload: ApiKeyConfigRequest):
    """Save Google AI Studio API key and model into local .env and reload settings live."""
    key = payload.gemini_api_key.strip()
    if len(key) < 10:
        raise HTTPException(status_code=400, detail="Please enter a valid Google AI Studio API key.")

    model = (payload.gemini_model or get_settings().gemini_model).strip()
    env_path = BASE_DIR / ".env"

    existing_lines: list[str] = []
    if env_path.exists():
        existing_lines = env_path.read_text(encoding="utf-8").splitlines()
    else:
        example = BASE_DIR / ".env.example"
        if example.exists():
            existing_lines = example.read_text(encoding="utf-8").splitlines()

    updated_lines = []
    saw_key = False
    saw_model = False
    for line in existing_lines:
        if line.startswith("GEMINI_API_KEY="):
            updated_lines.append(f"GEMINI_API_KEY={key}")
            saw_key = True
        elif line.startswith("GEMINI_MODEL="):
            updated_lines.append(f"GEMINI_MODEL={model}")
            saw_model = True
        else:
            updated_lines.append(line)

    if not saw_key:
        updated_lines.append(f"GEMINI_API_KEY={key}")
    if not saw_model:
        updated_lines.append(f"GEMINI_MODEL={model}")

    env_path.write_text("\n".join(updated_lines) + "\n", encoding="utf-8")
    os.environ["GEMINI_API_KEY"] = key
    os.environ["GEMINI_MODEL"] = model
    get_settings.cache_clear()

    return {"saved": True, "api_configured": True, "model": model}


@router.get("/api/dashboard-stats")
async def dashboard_stats():
    now = utc_now_iso()
    async with get_db() as db:
        ces_total = (await (await db.execute("SELECT COUNT(*) FROM questions_ces")).fetchone())[0]
        ces_due = (
            await (
                await db.execute(
                    "SELECT COUNT(*) FROM questions_ces WHERE next_review_date <= ?", (now,)
                )
            ).fetchone()
        )[0]
        pi_total = (await (await db.execute("SELECT COUNT(*) FROM questions_pi")).fetchone())[0]
        star_total = (await (await db.execute("SELECT COUNT(*) FROM star_stories")).fetchone())[0]
        scenarios_total = (await (await db.execute("SELECT COUNT(*) FROM interview_scenarios")).fetchone())[0]
        cur = await db.execute(
            "SELECT id, module, title, score_pct, total_questions, correct_count, duration_seconds, created_at "
            "FROM test_sessions ORDER BY id DESC LIMIT 12"
        )
        recent_sessions = [dict(r) for r in await cur.fetchall()]
        usage = await get_today_usage(db)

    return {
        "ces_total": ces_total,
        "ces_due": ces_due,
        "pi_total": pi_total,
        "star_total": star_total,
        "scenarios_total": scenarios_total,
        "recent_sessions": recent_sessions,
        "usage": usage,
    }


@router.get("/", response_class=HTMLResponse)
async def home_page(request: Request):
    return templates.TemplateResponse(
        request,
        "dashboard.html",
        {"active_page": "dashboard", "ces_categories": CES_CATEGORIES},
    )


@router.get("/ces-mock", response_class=HTMLResponse)
async def ces_mock_page(request: Request):
    return templates.TemplateResponse(
        request,
        "ces_exam.html",
        {
            "active_page": "ces-mock",
            "mode": "mock",
            "ces_categories": CES_CATEGORIES,
        },
    )


@router.get("/ces-drill", response_class=HTMLResponse)
async def ces_drill_page(request: Request):
    return templates.TemplateResponse(
        request,
        "ces_exam.html",
        {
            "active_page": "ces-drill",
            "mode": "drill",
            "ces_categories": CES_CATEGORIES,
        },
    )


@router.get("/pi-cognitive", response_class=HTMLResponse)
async def pi_cognitive_page(request: Request):
    return templates.TemplateResponse(
        request,
        "pi_cognitive.html",
        {"active_page": "pi-cognitive"},
    )


@router.get("/pi-behavioral", response_class=HTMLResponse)
async def pi_behavioral_page(request: Request):
    return templates.TemplateResponse(
        request,
        "pi_behavioral.html",
        {"active_page": "pi-behavioral", "adjectives": PI_ADJECTIVES},
    )


@router.get("/superintendent", response_class=HTMLResponse)
async def superintendent_page(request: Request):
    return templates.TemplateResponse(
        request,
        "superintendent.html",
        {
            "active_page": "superintendent",
            "company_profiles": COMPANY_PROFILES,
            "interview_domains": INTERVIEW_DOMAINS,
        },
    )


@router.get("/star-bank", response_class=HTMLResponse)
async def star_bank_page(request: Request):
    return templates.TemplateResponse(
        request,
        "star_bank.html",
        {"active_page": "star-bank"},
    )


@router.get("/question-bank", response_class=HTMLResponse)
async def question_bank_page(request: Request):
    return templates.TemplateResponse(
        request,
        "question_bank.html",
        {
            "active_page": "question-bank",
            "ces_categories": CES_CATEGORIES,
            "interview_domains": INTERVIEW_DOMAINS,
        },
    )
