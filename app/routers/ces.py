"""CES Simulator API endpoints (Mock Exam, Topic Drill, SM-2 Review, Batch AI Expansion)."""

from __future__ import annotations

import json
import random
from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.database import get_db, record_api_usage, utc_now_iso
from app.models import (
    CES_CATEGORIES,
    CES_MOCK_WEIGHTS,
    CESExpandRequest,
    CESSubmitRequest,
)
from app.services.deduplication import check_duplicate
from app.services.gemini_client import (
    GeminiConfigError,
    GeminiRateLimitError,
    GeminiService,
)
from app.services.spaced_repetition import update_sm2

router = APIRouter(prefix="/api/ces", tags=["CES Simulator"])


def _row_to_question(row) -> dict:
    keys = row.keys() if hasattr(row, "keys") else []
    return {
        "id": row["id"],
        "category": row["category"],
        "question_text": row["question_text"],
        "visual_svg": row["visual_svg"] if "visual_svg" in keys else None,
        "options": json.loads(row["options_json"]),
        "correct_index": row["correct_index"],
        "reference": row["reference"],
        "explanation": row["explanation"],
        "trap_explanation": row["trap_explanation"],
        "source": row["source"],
        "times_seen": row["times_seen"],
        "times_wrong": row["times_wrong"],
        "next_review_date": row["next_review_date"],
    }


@router.get("/categories")
async def list_ces_categories():
    """Return CES taxonomy with local bank counts and SM-2 due counts."""
    now = utc_now_iso()
    async with get_db() as db:
        cur = await db.execute(
            """
            SELECT category,
                   COUNT(*) AS total,
                   SUM(CASE WHEN next_review_date <= ? THEN 1 ELSE 0 END) AS due_count,
                   SUM(times_seen) AS seen_sum,
                   SUM(times_wrong) AS wrong_sum
            FROM questions_ces
            GROUP BY category
            """,
            (now,),
        )
        rows = {r["category"]: dict(r) for r in await cur.fetchall()}

    result = []
    for cat in CES_CATEGORIES:
        info = rows.get(cat, {})
        seen = info.get("seen_sum") or 0
        wrong = info.get("wrong_sum") or 0
        acc = round(((seen - wrong) / seen) * 100, 1) if seen > 0 else None
        result.append(
            {
                "category": cat,
                "mock_weight": CES_MOCK_WEIGHTS.get(cat, 8),
                "total": info.get("total") or 0,
                "due_count": info.get("due_count") or 0,
                "accuracy_pct": acc,
            }
        )
    return {"categories": result}


@router.get("/questions")
async def get_ces_questions(
    mode: str = Query("drill", pattern="^(mock|drill)$"),
    category: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=75),
):
    """
    Fetch CES questions from local SQLite bank with SM-2 priority:
    - Overdue / wrong questions come first, randomized within priority tiers.
    - 'mock' selects weighted questions across all 7 categories (default 65 Qs).
    """
    now = utc_now_iso()
    async with get_db() as db:
        if mode == "mock":
            selected: list[dict] = []
            selected_ids: set[int] = set()

            for cat, target_count in CES_MOCK_WEIGHTS.items():
                cur = await db.execute(
                    """
                    SELECT * FROM questions_ces
                    WHERE category = ?
                    ORDER BY
                        CASE WHEN next_review_date <= ? THEN 0 ELSE 1 END,
                        times_wrong DESC,
                        times_seen ASC,
                        RANDOM()
                    LIMIT ?
                    """,
                    (cat, now, target_count),
                )
                for r in await cur.fetchall():
                    if r["id"] not in selected_ids:
                        selected_ids.add(r["id"])
                        selected.append(_row_to_question(r))

            # Top up if any category had fewer rows than target_count
            desired_total = max(60, min(70, limit if limit >= 60 else 65))
            if len(selected) < desired_total:
                cur = await db.execute(
                    """
                    SELECT * FROM questions_ces
                    ORDER BY
                        CASE WHEN next_review_date <= ? THEN 0 ELSE 1 END,
                        times_wrong DESC,
                        RANDOM()
                    """,
                    (now,),
                )
                for r in await cur.fetchall():
                    if len(selected) >= desired_total:
                        break
                    if r["id"] not in selected_ids:
                        selected_ids.add(r["id"])
                        selected.append(_row_to_question(r))

            random.shuffle(selected)
            return {
                "mode": "mock",
                "time_limit_seconds": 65 * 60,
                "questions": [
                    {
                        "id": q["id"],
                        "category": q["category"],
                        "question_text": q["question_text"],
                        "visual_svg": q.get("visual_svg"),
                        "options": q["options"],
                        "source": q["source"],
                        "times_seen": q["times_seen"],
                        "times_wrong": q["times_wrong"],
                    }
                    for q in selected
                ],
            }

        # Topic Drill mode (10 questions by default)
        params: list = [now]
        where_clause = ""
        if category and category != "All Weakest Topics":
            if category not in CES_CATEGORIES:
                raise HTTPException(status_code=400, detail="Invalid CES category.")
            where_clause = "WHERE category = ?"
            params.insert(0, category)

        query = f"""
            SELECT * FROM questions_ces
            {where_clause}
            ORDER BY
                CASE WHEN next_review_date <= ? THEN 0 ELSE 1 END,
                (CAST(times_wrong AS REAL) / CASE WHEN times_seen = 0 THEN 1 ELSE times_seen END) DESC,
                times_seen ASC,
                RANDOM()
            LIMIT ?
        """
        params.append(limit)
        cur = await db.execute(query, params)
        rows = [_row_to_question(r) for r in await cur.fetchall()]

        return {
            "mode": "drill",
            "category": category or "All Weakest Topics",
            "time_limit_seconds": None,
            "questions": [
                {
                    "id": q["id"],
                    "category": q["category"],
                    "question_text": q["question_text"],
                    "visual_svg": q.get("visual_svg"),
                    "hint_reference": q["reference"],
                    "options": q["options"],
                    "source": q["source"],
                    "times_seen": q["times_seen"],
                    "times_wrong": q["times_wrong"],
                }
                for q in rows
            ],
        }


@router.post("/submit")
async def submit_ces_test(payload: CESSubmitRequest):
    """Grade CES test, update SM-2 spaced repetition per question, and return full review."""
    if not payload.answers:
        raise HTTPException(status_code=400, detail="No answers submitted.")

    q_ids = [item.question_id for item in payload.answers]
    placeholders = ",".join("?" for _ in q_ids)

    async with get_db() as db:
        cur = await db.execute(
            f"SELECT * FROM questions_ces WHERE id IN ({placeholders})",
            q_ids,
        )
        db_rows = {r["id"]: dict(r) for r in await cur.fetchall()}

        total = len(payload.answers)
        correct_count = 0
        cat_stats: dict[str, dict[str, int]] = {}
        review_items = []

        for ans in payload.answers:
            row = db_rows.get(ans.question_id)
            if not row:
                continue
            options = json.loads(row["options_json"])
            is_correct = ans.selected_index == row["correct_index"]
            if is_correct:
                correct_count += 1

            cat = row["category"]
            if cat not in cat_stats:
                cat_stats[cat] = {"total": 0, "correct": 0}
            cat_stats[cat]["total"] += 1
            if is_correct:
                cat_stats[cat]["correct"] += 1

            sm2 = update_sm2(
                is_correct=is_correct,
                ease_factor=row["ease_factor"],
                interval_days=row["interval_days"],
                repetitions=row["repetitions"],
                times_seen=row["times_seen"],
                times_wrong=row["times_wrong"],
            )
            await db.execute(
                """
                UPDATE questions_ces
                SET times_seen = ?, times_wrong = ?, ease_factor = ?,
                    interval_days = ?, repetitions = ?, next_review_date = ?
                WHERE id = ?
                """,
                (
                    sm2.times_seen,
                    sm2.times_wrong,
                    sm2.ease_factor,
                    sm2.interval_days,
                    sm2.repetitions,
                    sm2.next_review_date,
                    row["id"],
                ),
            )

            review_items.append(
                {
                    "question_id": row["id"],
                    "category": cat,
                    "question_text": row["question_text"],
                    "visual_svg": row.get("visual_svg"),
                    "options": options,
                    "selected_index": ans.selected_index,
                    "correct_index": row["correct_index"],
                    "is_correct": is_correct,
                    "reference": row["reference"],
                    "explanation": row["explanation"],
                    "trap_explanation": row["trap_explanation"],
                    "next_review_days": sm2.interval_days,
                }
            )

        score_pct = round((correct_count / total) * 100, 1) if total > 0 else 0.0
        category_breakdown = [
            {
                "category": cat,
                "correct": st["correct"],
                "total": st["total"],
                "pct": round((st["correct"] / st["total"]) * 100, 1) if st["total"] else 0.0,
            }
            for cat, st in cat_stats.items()
        ]

        title = (
            f"CES Mock Exam ({total} Qs)"
            if payload.mode == "ces_mock"
            else f"CES Drill: {payload.category or 'Mixed'}"
        )
        await db.execute(
            """
            INSERT INTO test_sessions (module, title, score_pct, total_questions, correct_count, duration_seconds, details_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload.mode,
                title,
                score_pct,
                total,
                correct_count,
                payload.duration_seconds,
                json.dumps({"category_breakdown": category_breakdown}),
                utc_now_iso(),
            ),
        )
        await db.commit()

    weakest = sorted(category_breakdown, key=lambda x: x["pct"])[:2]
    if score_pct >= 85.0:
        tier = "Command Ready (Tier 1)"
        summary = "Strong Management-Level command mastery. Keep SM-2 spaced repetition active and focus on speed under 65-min mock conditions."
    elif score_pct >= 70.0:
        tier = "Passable — Needs Polishing"
        summary = "Meets the 70% Seagull CES threshold, but borderline traps remain. Drill your lowest categories and review every distractor trap below."
    else:
        tier = "At Risk — Targeted Drill Required"
        summary = "Below the 70% company CES threshold. Focus immediately on your weakest categories and re-run SM-2 drills daily for 5–7 days."

    return {
        "score_pct": score_pct,
        "correct_count": correct_count,
        "total_questions": total,
        "duration_seconds": payload.duration_seconds,
        "passed": score_pct >= 70.0,
        "category_breakdown": category_breakdown,
        "readiness_verdict": {
            "tier": tier,
            "summary": summary,
            "weakest_categories": [w["category"] for w in weakest if w["pct"] < 85.0],
        },
        "review": review_items,
    }


@router.post("/expand")
async def expand_ces_bank(payload: CESExpandRequest):
    """
    Generate 15-20 fresh CES questions in ONE Gemini API call, deduplicate against SQLite,
    and insert only genuinely unique questions.
    """
    if payload.category not in CES_CATEGORIES:
        raise HTTPException(status_code=400, detail="Invalid CES category.")

    async with get_db() as db:
        cur = await db.execute(
            "SELECT question_text, normalized_text FROM questions_ces WHERE category = ?",
            (payload.category,),
        )
        rows = await cur.fetchall()
        existing_prompts = [r["question_text"] for r in rows]
        existing_norms = [r["normalized_text"] for r in rows]

    service = GeminiService()
    try:
        batch, grounding_used = await service.generate_ces_batch(
            category=payload.category,
            count=payload.count,
            existing_sample_prompts=existing_prompts,
            use_search_grounding=payload.use_search_grounding,
        )
    except GeminiConfigError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except GeminiRateLimitError as exc:
        raise HTTPException(status_code=429, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Gemini generation failed: {exc}") from exc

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
                INSERT OR IGNORE INTO questions_ces (
                    category, question_text, normalized_text, options_json, correct_index,
                    reference, explanation, trap_explanation, difficulty, source,
                    times_seen, times_wrong, ease_factor, interval_days, repetitions,
                    next_review_date, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'Management', 'gemini', 0, 0, 2.5, 0, 0, ?, ?)
                """,
                (
                    payload.category,
                    q.question_text.strip(),
                    dedup.normalized_text,
                    json.dumps(q.options),
                    q.correct_index,
                    q.reference.strip(),
                    q.explanation.strip(),
                    q.trap_explanation.strip(),
                    now,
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
        "category": payload.category,
        "generated_by_ai": len(batch.questions),
        "inserted": inserted,
        "duplicates_skipped": duplicates_skipped,
        "grounding_used": grounding_used,
    }


@router.get("/bank")
async def browse_ces_bank(
    category: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = Query(100, ge=1, le=300),
):
    """Browse local SQLite CES questions."""
    conditions = []
    params: list = []
    if category:
        conditions.append("category = ?")
        params.append(category)
    if search:
        conditions.append("(question_text LIKE ? OR reference LIKE ?)")
        like = f"%{search.strip()}%"
        params.extend([like, like])

    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    params.append(limit)

    async with get_db() as db:
        cur = await db.execute(
            f"SELECT * FROM questions_ces {where} ORDER BY id DESC LIMIT ?",
            params,
        )
        items = [_row_to_question(r) for r in await cur.fetchall()]
    return {"count": len(items), "questions": items}


@router.get("/storm-scenario")
async def get_storm_scenario():
    """Return one high-stakes Emergency / Weather / IMDG scenario card directly from local SQLite (0 API tokens)."""
    async with get_db() as db:
        cur = await db.execute(
            """
            SELECT * FROM questions_ces
            WHERE category IN (
                'Emergency Response',
                'Container Stowage, Lashing, CSM & Cargo Securing',
                'IMDG Code'
            )
            ORDER BY RANDOM()
            LIMIT 1
            """
        )
        row = await cur.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="No scenario questions available.")
    return {"scenario": _row_to_question(row)}
