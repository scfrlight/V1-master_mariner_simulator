"""Superintendent Interview Simulator & STAR Story Bank CRUD endpoints."""

from __future__ import annotations

import json

from typing import Optional

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.database import get_db, utc_now_iso
from app.models import (
    COMPANY_PROFILES,
    InterviewReplyRequest,
    InterviewStartRequest,
    StarStoryCreate,
    StarStoryUpdate,
)
from app.services.gemini_client import (
    GeminiConfigError,
    GeminiRateLimitError,
    GeminiService,
)
from app.services.seed_interview_scenarios import INTERVIEW_DOMAINS, SHORT_DOMAIN_LABELS

router = APIRouter(prefix="/api", tags=["Superintendent Interview & STAR Bank"])


# ---------------------------------------------------------------------------
# STAR Story Bank CRUD
# ---------------------------------------------------------------------------

@router.get("/star")
async def list_star_stories():
    async with get_db() as db:
        cur = await db.execute("SELECT * FROM star_stories ORDER BY updated_at DESC, id DESC")
        stories = [dict(r) for r in await cur.fetchall()]
    return {"stories": stories}


@router.post("/star")
async def create_star_story(payload: StarStoryCreate):
    now = utc_now_iso()
    async with get_db() as db:
        cur = await db.execute(
            """
            INSERT INTO star_stories (
                title, tags, vessel_context, situation, task, action, result,
                lesson_learned, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload.title.strip(),
                payload.tags.strip(),
                payload.vessel_context.strip(),
                payload.situation.strip(),
                payload.task.strip(),
                payload.action.strip(),
                payload.result.strip(),
                payload.lesson_learned.strip(),
                now,
                now,
            ),
        )
        new_id = cur.lastrowid
        await db.commit()
        cur = await db.execute("SELECT * FROM star_stories WHERE id = ?", (new_id,))
        story = dict(await cur.fetchone())
    return {"story": story}


@router.put("/star/{story_id}")
async def update_star_story(story_id: int, payload: StarStoryUpdate):
    now = utc_now_iso()
    async with get_db() as db:
        cur = await db.execute(
            """
            UPDATE star_stories
            SET title = ?, tags = ?, vessel_context = ?, situation = ?, task = ?,
                action = ?, result = ?, lesson_learned = ?, updated_at = ?
            WHERE id = ?
            """,
            (
                payload.title.strip(),
                payload.tags.strip(),
                payload.vessel_context.strip(),
                payload.situation.strip(),
                payload.task.strip(),
                payload.action.strip(),
                payload.result.strip(),
                payload.lesson_learned.strip(),
                now,
                story_id,
            ),
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="STAR story not found.")
        await db.commit()
        cur = await db.execute("SELECT * FROM star_stories WHERE id = ?", (story_id,))
        story = dict(await cur.fetchone())
    return {"story": story}


@router.delete("/star/{story_id}")
async def delete_star_story(story_id: int):
    async with get_db() as db:
        cur = await db.execute("DELETE FROM star_stories WHERE id = ?", (story_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="STAR story not found.")
        await db.commit()
    return {"deleted": True, "id": story_id}


# ---------------------------------------------------------------------------
# Marine Superintendent Interview Role-Play
# ---------------------------------------------------------------------------

async def _load_star_context(include: bool, topic: str = "") -> list[dict]:
    if not include:
        return []
    async with get_db() as db:
        cur = await db.execute("SELECT * FROM star_stories ORDER BY updated_at DESC, id DESC")
        all_rows = [dict(r) for r in await cur.fetchall()]
    if not topic or len(all_rows) <= 8:
        return all_rows[:8]

    tokens = [t.lower() for t in topic.replace(",", " ").split() if len(t) > 2]
    scored = []
    for row in all_rows:
        hay = f"{row['title']} {row['tags']} {row['situation']}".lower()
        hits = sum(1 for tok in tokens if tok in hay)
        scored.append((hits, row["id"], row))
    scored.sort(key=lambda x: (-x[0], -x[1]))
    return [item[2] for item in scored[:8]]


@router.get("/interview/profiles")
async def get_company_profiles():
    return {"profiles": COMPANY_PROFILES}


@router.post("/interview/start")
async def start_interview(payload: InterviewStartRequest):
    if payload.company_profile not in COMPANY_PROFILES:
        raise HTTPException(status_code=400, detail="Invalid company profile.")

    stories = await _load_star_context(payload.include_star_stories, payload.focus_topic)
    service = GeminiService()
    try:
        question = await service.start_superintendent_interview(
            company_profile=payload.company_profile,
            focus_topic=payload.focus_topic,
            star_stories=stories,
            language=payload.language,
        )
    except GeminiConfigError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except GeminiRateLimitError as exc:
        raise HTTPException(status_code=429, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Failed to start interview: {exc}") from exc

    return {
        "company_profile": payload.company_profile,
        "focus_topic": payload.focus_topic,
        "question": question,
        "star_stories_attached": len(stories),
    }


@router.post("/interview/reply")
async def reply_interview(payload: InterviewReplyRequest):
    if payload.company_profile not in COMPANY_PROFILES:
        raise HTTPException(status_code=400, detail="Invalid company profile.")

    stories = await _load_star_context(payload.include_star_stories, payload.focus_topic)
    history_dicts = [{"role": m.role, "content": m.content} for m in payload.history]
    service = GeminiService()

    try:
        evaluation = await service.evaluate_superintendent_answer(
            company_profile=payload.company_profile,
            focus_topic=payload.focus_topic,
            history=history_dicts,
            user_answer=payload.user_answer,
            star_stories=stories,
            language=payload.language,
        )
    except GeminiConfigError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except GeminiRateLimitError as exc:
        raise HTTPException(status_code=429, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Interview evaluation failed: {exc}") from exc

    eval_dict = evaluation.model_dump()
    word_count = len(eval_dict["polished_answer"].split())

    async with get_db() as db:
        await db.execute(
            """
            INSERT INTO test_sessions (module, title, score_pct, total_questions, correct_count, duration_seconds, details_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "superintendent",
                f"Interview ({payload.company_profile}) — {payload.focus_topic}",
                float(eval_dict["score"] * 10),
                1,
                1 if eval_dict["score"] >= 7 else 0,
                0,
                json.dumps({"score": eval_dict["score"], "company": payload.company_profile}),
                utc_now_iso(),
            ),
        )
        await db.commit()

    return {
        "evaluation": eval_dict,
        "polished_word_count": word_count,
    }


# ---------------------------------------------------------------------------
# 300-Scenario Offline & Hybrid Superintendent Bank
# ---------------------------------------------------------------------------

class ScenarioMarkRequest(BaseModel):
    score: int = Field(ge=1, le=10)


@router.get("/interview/domains")
async def get_interview_domains():
    """Return the 10 Master Mariner duty domains with total and practiced counts."""
    async with get_db() as db:
        cur = await db.execute(
            """
            SELECT domain,
                   COUNT(*) AS total,
                   SUM(CASE WHEN times_practiced > 0 THEN 1 ELSE 0 END) AS practiced
            FROM interview_scenarios
            GROUP BY domain
            """
        )
        rows = {r["domain"]: dict(r) for r in await cur.fetchall()}

    domains = []
    for d in INTERVIEW_DOMAINS:
        info = rows.get(d, {})
        domains.append(
            {
                "domain": d,
                "short_label": SHORT_DOMAIN_LABELS.get(d, d),
                "total": info.get("total", 0),
                "practiced": info.get("practiced", 0),
            }
        )
    return {"domains": domains}


@router.get("/interview/scenarios")
async def list_or_draw_scenarios(
    domain: Optional[str] = Query(None),
    company_style: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    random_one: bool = Query(False),
    limit: int = Query(50, ge=1, le=300),
):
    """Browse or draw least-practiced scenario from the 300-scenario Superintendent bank."""
    conditions = []
    params: list = []
    if domain:
        conditions.append("domain = ?")
        params.append(domain)
    if company_style:
        conditions.append("company_style = ?")
        params.append(company_style)
    if search:
        conditions.append("(question_text LIKE ? OR subtopic LIKE ? OR what_superintendent_tests LIKE ?)")
        like = f"%{search.strip()}%"
        params.extend([like, like, like])

    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""

    async with get_db() as db:
        if random_one:
            cur = await db.execute(
                f"SELECT * FROM interview_scenarios {where} ORDER BY times_practiced ASC, RANDOM() LIMIT 1",
                params,
            )
            row = await cur.fetchone()
            return {"scenario": dict(row) if row else None}

        params.append(limit)
        cur = await db.execute(
            f"SELECT * FROM interview_scenarios {where} ORDER BY id ASC LIMIT ?",
            params,
        )
        items = [dict(r) for r in await cur.fetchall()]
    return {"count": len(items), "scenarios": items}


@router.post("/interview/scenarios/{scenario_id}/mark")
async def mark_scenario_practiced(scenario_id: int, payload: ScenarioMarkRequest):
    """Record self-assessment or AI score for a scenario from the 300-scenario bank."""
    async with get_db() as db:
        cur = await db.execute(
            "UPDATE interview_scenarios SET times_practiced = times_practiced + 1, last_score = ? WHERE id = ?",
            (payload.score, scenario_id),
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Scenario not found.")
        await db.commit()
    return {"updated": True, "id": scenario_id, "score": payload.score}
