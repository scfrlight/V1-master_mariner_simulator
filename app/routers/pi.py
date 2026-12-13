"""PI Cognitive (50 in 12 min) & PI Behavioral (4-factor) API endpoints."""

from __future__ import annotations

import json
import random
from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.config import get_settings
from app.database import get_db, record_api_usage, utc_now_iso
from app.models import PIBehavioralRequest, PIExpandRequest, PISubmitRequest
from app.services.deduplication import check_duplicate
from app.services.gemini_client import (
    GeminiConfigError,
    GeminiRateLimitError,
    GeminiService,
)
from app.services.pi_behavioral import (
    PI_ADJECTIVES,
    build_local_behavioral_fallback,
    score_pi_factors,
)

router = APIRouter(prefix="/api/pi", tags=["PI & Cognitive Simulator"])


@router.get("/stats")
async def get_pi_stats():
    """Return local SQLite counts for PI LI (PLI) by question type."""
    async with get_db() as db:
        cur = await db.execute(
            "SELECT q_type, COUNT(*) AS cnt FROM questions_pi GROUP BY q_type"
        )
        counts = {r["q_type"]: r["cnt"] for r in await cur.fetchall()}
    return {
        "total": sum(counts.values()),
        "numerical": counts.get("numerical", 0),
        "verbal": counts.get("verbal", 0),
        "abstract": counts.get("abstract", 0),
    }


@router.get("/cognitive/start")
async def start_pi_cognitive(
    count: int = Query(50, ge=5, le=50),
    q_type: str = Query("mixed", pattern="^(mixed|numerical|verbal|abstract)$"),
):
    """Fetch PI Cognitive questions from local SQLite (balanced 50-Q mix or focused single-type drill)."""
    async with get_db() as db:
        selected: list[dict] = []
        seen_ids: set[int] = set()

        if q_type != "mixed":
            cur = await db.execute(
                """
                SELECT * FROM questions_pi
                WHERE q_type = ?
                ORDER BY times_seen ASC, RANDOM()
                LIMIT ?
                """,
                (q_type, count),
            )
            for r in await cur.fetchall():
                seen_ids.add(r["id"])
                selected.append(
                    {
                        "id": r["id"],
                        "q_type": r["q_type"],
                        "question_text": r["question_text"],
                        "visual_svg": r["visual_svg"],
                        "options": json.loads(r["options_json"]),
                        "source": r["source"],
                    }
                )
        else:
            target_per_type = {
                "numerical": round(count * 0.36),
                "verbal": round(count * 0.34),
                "abstract": count - round(count * 0.36) - round(count * 0.34),
            }

            for qt, target in target_per_type.items():
                cur = await db.execute(
                    """
                    SELECT * FROM questions_pi
                    WHERE q_type = ?
                    ORDER BY times_seen ASC, RANDOM()
                    LIMIT ?
                    """,
                    (qt, target),
                )
                for r in await cur.fetchall():
                    seen_ids.add(r["id"])
                    selected.append(
                        {
                            "id": r["id"],
                            "q_type": r["q_type"],
                            "question_text": r["question_text"],
                            "visual_svg": r["visual_svg"],
                            "options": json.loads(r["options_json"]),
                            "source": r["source"],
                        }
                    )

            if len(selected) < count:
                cur = await db.execute("SELECT * FROM questions_pi ORDER BY RANDOM()")
                for r in await cur.fetchall():
                    if len(selected) >= count:
                        break
                    if r["id"] not in seen_ids:
                        seen_ids.add(r["id"])
                        selected.append(
                            {
                                "id": r["id"],
                                "q_type": r["q_type"],
                                "question_text": r["question_text"],
                                "visual_svg": r["visual_svg"],
                                "options": json.loads(r["options_json"]),
                                "source": r["source"],
                            }
                        )

    random.shuffle(selected)
    time_limit = 12 * 60 if q_type == "mixed" and count >= 40 else max(180, len(selected) * 15)
    return {
        "q_type": q_type,
        "time_limit_seconds": time_limit,
        "total_questions": len(selected),
        "negative_marking": False,
        "questions": selected,
    }


@router.post("/cognitive/submit")
async def submit_pi_cognitive(payload: PISubmitRequest):
    """Score PI Cognitive test (no negative marking) and compute speed & accuracy per type."""
    if not payload.answers:
        raise HTTPException(status_code=400, detail="No answers submitted.")

    q_ids = [a.question_id for a in payload.answers]
    placeholders = ",".join("?" for _ in q_ids)

    async with get_db() as db:
        cur = await db.execute(
            f"SELECT * FROM questions_pi WHERE id IN ({placeholders})",
            q_ids,
        )
        db_rows = {r["id"]: dict(r) for r in await cur.fetchall()}

        total = len(payload.answers)
        answered_count = 0
        correct_count = 0
        type_stats: dict[str, dict] = {
            "numerical": {"total": 0, "answered": 0, "correct": 0, "time_ms": 0},
            "verbal": {"total": 0, "answered": 0, "correct": 0, "time_ms": 0},
            "abstract": {"total": 0, "answered": 0, "correct": 0, "time_ms": 0},
        }
        review_items = []

        for ans in payload.answers:
            row = db_rows.get(ans.question_id)
            if not row:
                continue
            qt = row["q_type"]
            options = json.loads(row["options_json"])
            is_answered = ans.selected_index is not None
            is_correct = is_answered and (ans.selected_index == row["correct_index"])

            if is_answered:
                answered_count += 1
            if is_correct:
                correct_count += 1

            st = type_stats.setdefault(qt, {"total": 0, "answered": 0, "correct": 0, "time_ms": 0})
            st["total"] += 1
            if is_answered:
                st["answered"] += 1
            if is_correct:
                st["correct"] += 1
            st["time_ms"] += max(0, ans.time_spent_ms)

            await db.execute(
                "UPDATE questions_pi SET times_seen = times_seen + 1, times_wrong = times_wrong + ? WHERE id = ?",
                (0 if is_correct else 1, row["id"]),
            )

            review_items.append(
                {
                    "question_id": row["id"],
                    "q_type": qt,
                    "question_text": row["question_text"],
                    "visual_svg": row["visual_svg"],
                    "options": options,
                    "selected_index": ans.selected_index,
                    "correct_index": row["correct_index"],
                    "is_correct": is_correct,
                    "flagged": ans.flagged,
                    "time_spent_sec": round(ans.time_spent_ms / 1000, 1),
                    "explanation": row["explanation"],
                }
            )

        score_pct = round((correct_count / total) * 100, 1) if total else 0.0
        avg_sec_per_q = round(payload.duration_seconds / max(1, answered_count), 1)

        breakdown = []
        for qt, st in type_stats.items():
            if st["total"] == 0:
                continue
            acc = round((st["correct"] / st["total"]) * 100, 1)
            avg_t = round((st["time_ms"] / 1000) / max(1, st["answered"]), 1)
            breakdown.append(
                {
                    "q_type": qt,
                    "total": st["total"],
                    "answered": st["answered"],
                    "correct": st["correct"],
                    "accuracy_pct": acc,
                    "avg_sec": avg_t,
                }
            )

        await db.execute(
            """
            INSERT INTO test_sessions (module, title, score_pct, total_questions, correct_count, duration_seconds, details_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "pi_cognitive",
                f"PI Cognitive ({correct_count}/{total})",
                score_pct,
                total,
                correct_count,
                payload.duration_seconds,
                json.dumps({"breakdown": breakdown, "avg_sec_per_q": avg_sec_per_q}),
                utc_now_iso(),
            ),
        )
        await db.commit()

    weakest_type = min(breakdown, key=lambda b: b["accuracy_pct"]) if breakdown else None
    slowest_type = max(breakdown, key=lambda b: b["avg_sec"]) if breakdown else None
    if correct_count >= 35:
        pi_tier = "Senior Executive / Maersk Top Band (35+ / 50)"
        pi_summary = "Outstanding rapid cognitive processing. Maintain rhythm at <=14s/question without overthinking."
    elif correct_count >= 28:
        pi_tier = "Competitive Command Band (28–34 / 50)"
        pi_summary = "Solid baseline for fleet screening. Shaving 2–3 seconds off your slowest category will push you into the top quartile."
    else:
        pi_tier = "Speed & Pattern Drill Needed (<28 / 50)"
        pi_summary = "Skip hard arithmetic faster (use Flag & Skip within 15s) and drill abstract visual rotations daily for 7–10 days."

    return {
        "raw_score": correct_count,
        "total_questions": total,
        "answered_count": answered_count,
        "score_pct": score_pct,
        "duration_seconds": payload.duration_seconds,
        "avg_sec_per_question": avg_sec_per_q,
        "breakdown": breakdown,
        "readiness_verdict": {
            "tier": pi_tier,
            "summary": pi_summary,
            "weakest_type": weakest_type["q_type"] if weakest_type else None,
            "slowest_type": slowest_type["q_type"] if slowest_type else None,
        },
        "review": review_items,
    }


@router.post("/cognitive/expand")
async def expand_pi_bank(payload: PIExpandRequest):
    """Batch-generate 15-20 PI Cognitive questions via Gemini and store unique items in SQLite."""
    async with get_db() as db:
        cur = await db.execute("SELECT question_text, normalized_text FROM questions_pi")
        rows = await cur.fetchall()
        existing_prompts = [r["question_text"] for r in rows]
        existing_norms = [r["normalized_text"] for r in rows]

    service = GeminiService()
    try:
        batch = await service.generate_pi_batch(
            q_type=payload.q_type,
            count=payload.count,
            existing_sample_prompts=existing_prompts,
        )
    except GeminiConfigError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except GeminiRateLimitError as exc:
        raise HTTPException(status_code=429, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Gemini PI generation failed: {exc}") from exc

    inserted = 0
    duplicates_skipped = 0
    now = utc_now_iso()

    async with get_db() as db:
        for q in batch.questions:
            dedup = check_duplicate(q.question_text, existing_norms)
            if dedup.is_duplicate:
                duplicates_skipped += 1
                continue

            cur = await db.execute(
                """
                INSERT OR IGNORE INTO questions_pi (
                    q_type, question_text, normalized_text, visual_svg, options_json,
                    correct_index, explanation, source, times_seen, times_wrong, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, 'gemini', 0, 0, ?)
                """,
                (
                    q.q_type,
                    q.question_text.strip(),
                    dedup.normalized_text,
                    q.visual_svg,
                    json.dumps(q.options),
                    q.correct_index,
                    q.explanation.strip(),
                    now,
                ),
            )
            if cur.rowcount > 0:
                inserted += 1
                existing_norms.append(dedup.normalized_text)
            else:
                duplicates_skipped += 1

        if inserted > 0:
            await record_api_usage(db, requests_delta=0, questions_delta=inserted)
        await db.commit()

    return {
        "q_type": payload.q_type,
        "generated_by_ai": len(batch.questions),
        "inserted": inserted,
        "duplicates_skipped": duplicates_skipped,
    }


@router.get("/bank")
async def browse_pi_bank(
    q_type: Optional[str] = Query(None),
    limit: int = Query(100, ge=1, le=300),
):
    """Browse local SQLite PI Cognitive questions."""
    where = "WHERE q_type = ?" if q_type in ("numerical", "verbal", "abstract") else ""
    params = [q_type, limit] if where else [limit]

    async with get_db() as db:
        cur = await db.execute(
            f"SELECT * FROM questions_pi {where} ORDER BY id DESC LIMIT ?",
            params,
        )
        rows = [
            {
                "id": r["id"],
                "q_type": r["q_type"],
                "question_text": r["question_text"],
                "visual_svg": r["visual_svg"],
                "options": json.loads(r["options_json"]),
                "correct_index": r["correct_index"],
                "explanation": r["explanation"],
                "source": r["source"],
                "times_seen": r["times_seen"],
                "times_wrong": r["times_wrong"],
            }
            for r in await cur.fetchall()
        ]
    return {"count": len(rows), "questions": rows}


@router.get("/behavioral/adjectives")
async def get_behavioral_adjectives():
    """Return the 36 PI Behavioral checklist adjectives."""
    return {"adjectives": PI_ADJECTIVES}


@router.post("/behavioral/analyze")
async def analyze_behavioral_profile(payload: PIBehavioralRequest):
    """Compute 4-factor PI profile (A, B, C, D) and return AI-tailored Master Mariner talking points."""
    if len(payload.self_adjectives) < 3 or len(payload.expected_adjectives) < 3:
        raise HTTPException(
            status_code=400,
            detail="Please select at least 3 adjectives in both Self-Concept and Expected-by-Others columns.",
        )

    self_scores = score_pi_factors(payload.self_adjectives)
    expected_scores = score_pi_factors(payload.expected_adjectives)

    ai_used = False
    ai_warning = None

    if payload.use_ai and get_settings().has_valid_api_key:
        try:
            service = GeminiService()
            analysis_obj = await service.analyze_pi_behavioral(
                self_scores=self_scores,
                expected_scores=expected_scores,
                self_adjectives=payload.self_adjectives,
                expected_adjectives=payload.expected_adjectives,
            )
            analysis = analysis_obj.model_dump()
            ai_used = True
        except GeminiRateLimitError as exc:
            analysis = build_local_behavioral_fallback(self_scores, expected_scores)
            ai_warning = str(exc)
        except Exception as exc:
            analysis = build_local_behavioral_fallback(self_scores, expected_scores)
            ai_warning = f"Using local PI behavioral analysis (Gemini fallback: {exc})"
    else:
        analysis = build_local_behavioral_fallback(self_scores, expected_scores)
        if payload.use_ai and not get_settings().has_valid_api_key:
            ai_warning = "GEMINI_API_KEY not configured — showing deterministic 4-factor PI analysis."

    async with get_db() as db:
        await db.execute(
            """
            INSERT INTO test_sessions (module, title, score_pct, total_questions, correct_count, duration_seconds, details_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "pi_behavioral",
                f"PI Behavioral: {analysis['profile_archetype']}",
                None,
                len(payload.self_adjectives) + len(payload.expected_adjectives),
                0,
                0,
                json.dumps({"self_scores": self_scores, "expected_scores": expected_scores}),
                utc_now_iso(),
            ),
        )
        await db.commit()

    return {
        "self_scores": self_scores,
        "expected_scores": expected_scores,
        "ai_used": ai_used,
        "ai_warning": ai_warning,
        "analysis": analysis,
    }
