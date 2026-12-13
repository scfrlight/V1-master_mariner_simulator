"""Idempotent database seeding for CES v6.x, PI LI (PLI) cognitive, visual cards, and STAR stories."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from app.database import get_db, init_db, utc_now_iso
from app.services.deduplication import normalize_text
from app.services.seed_ces_data import CES_SEED_QUESTIONS
from app.services.seed_interview_scenarios import INTERVIEW_SCENARIOS_300
from app.services.seed_pi_data import PI_SEED_QUESTIONS, STAR_SEED_STORIES
from app.services.seed_star_part1 import _PART1_RAW
from app.services.seed_star_part2 import _PART2_RAW
from app.services.seed_visual_cards import CES_VISUAL_QUESTIONS, PI_VISUAL_EXTRA_QUESTIONS


def _all_star_seeds() -> list[dict]:
    items = list(STAR_SEED_STORIES)
    for row in list(_PART1_RAW) + list(_PART2_RAW):
        items.append(
            {
                "title": row[0],
                "tags": row[1],
                "vessel_context": row[2],
                "situation": row[3],
                "task": row[4],
                "action": row[5],
                "result": row[6],
                "lesson_learned": row[7],
            }
        )
    return items


async def seed_database(db_path: Optional[Path] = None, force_if_empty_only: bool = True) -> dict:
    """
    Seed SQLite database with CES Management Deck questions (text + visual SVG diagrams),
    PI LI (PLI) cognitive questions (Numerical, Verbal, Abstract SVG), and STAR stories.
    Idempotent: uses normalized_text uniqueness to prevent duplicate rows.
    """
    await init_db(db_path)
    now = utc_now_iso()
    stats = {"ces_inserted": 0, "pi_inserted": 0, "star_inserted": 0, "scenarios_inserted": 0}

    all_ces = list(CES_SEED_QUESTIONS) + list(CES_VISUAL_QUESTIONS)
    all_pi = list(PI_SEED_QUESTIONS) + list(PI_VISUAL_EXTRA_QUESTIONS)
    all_stars = _all_star_seeds()

    async with get_db(db_path) as db:
        if force_if_empty_only:
            cur = await db.execute("SELECT COUNT(*) FROM questions_ces")
            ces_count = (await cur.fetchone())[0]
            cur = await db.execute("SELECT COUNT(*) FROM questions_pi")
            pi_count = (await cur.fetchone())[0]
            cur = await db.execute("SELECT COUNT(*) FROM star_stories")
            star_count = (await cur.fetchone())[0]
            cur = await db.execute("SELECT COUNT(*) FROM interview_scenarios")
            scen_count = (await cur.fetchone())[0]
            cur = await db.execute("SELECT COUNT(*) FROM interview_scenarios WHERE question_text LIKE '[%]%'")
            legacy_templated = (await cur.fetchone())[0]
            if (
                ces_count >= len(all_ces)
                and pi_count >= len(all_pi)
                and star_count >= len(all_stars)
                and scen_count >= len(INTERVIEW_SCENARIOS_300)
                and legacy_templated == 0
            ):
                return stats

        # Seed CES questions (text + SVG diagrams)
        for item in all_ces:
            norm = normalize_text(item["question_text"])
            cur = await db.execute(
                """
                INSERT OR IGNORE INTO questions_ces (
                    category, question_text, normalized_text, visual_svg, options_json, correct_index,
                    reference, explanation, trap_explanation, difficulty, source,
                    times_seen, times_wrong, ease_factor, interval_days, repetitions,
                    next_review_date, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Management', 'seed', 0, 0, 2.5, 0, 0, ?, ?)
                """,
                (
                    item["category"],
                    item["question_text"],
                    norm,
                    item.get("visual_svg"),
                    json.dumps(item["options"]),
                    item["correct_index"],
                    item["reference"],
                    item["explanation"],
                    item["trap_explanation"],
                    now,
                    now,
                ),
            )
            stats["ces_inserted"] += cur.rowcount

        # Seed PI LI (PLI) questions
        for item in all_pi:
            norm = normalize_text(item["question_text"])
            cur = await db.execute(
                """
                INSERT OR IGNORE INTO questions_pi (
                    q_type, question_text, normalized_text, visual_svg, options_json,
                    correct_index, explanation, source, times_seen, times_wrong, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, 'seed', 0, 0, ?)
                """,
                (
                    item["q_type"],
                    item["question_text"],
                    norm,
                    item.get("visual_svg"),
                    json.dumps(item["options"]),
                    item["correct_index"],
                    item["explanation"],
                    now,
                ),
            )
            stats["pi_inserted"] += cur.rowcount

        # Seed 203+ STAR command stories idempotently by title while preserving user stories
        cur = await db.execute("SELECT LOWER(TRIM(title)) FROM star_stories")
        existing_star_titles = {r[0] for r in await cur.fetchall()}
        for story in all_stars:
            if story["title"].strip().lower() in existing_star_titles:
                continue
            cur = await db.execute(
                """
                INSERT INTO star_stories (
                    title, tags, vessel_context, situation, task, action, result,
                    lesson_learned, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    story["title"],
                    story["tags"],
                    story["vessel_context"],
                    story["situation"],
                    story["task"],
                    story["action"],
                    story["result"],
                    story["lesson_learned"],
                    now,
                    now,
                ),
            )
            if cur.rowcount > 0:
                existing_star_titles.add(story["title"].strip().lower())
                stats["star_inserted"] += cur.rowcount

        # Replace legacy templated scenarios if present, then seed 300 natural scenarios
        await db.execute("DELETE FROM interview_scenarios WHERE question_text LIKE '[%]%'")
        for scen in INTERVIEW_SCENARIOS_300:
            norm = normalize_text(scen["question_text"])
            cur = await db.execute(
                """
                INSERT OR IGNORE INTO interview_scenarios (
                    domain, subtopic, company_style, question_text, normalized_text,
                    what_superintendent_tests, red_flags, model_answer_points,
                    times_practiced, last_score, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, NULL, ?)
                """,
                (
                    scen["domain"],
                    scen["subtopic"],
                    scen["company_style"],
                    scen["question_text"],
                    norm,
                    scen["what_superintendent_tests"],
                    scen["red_flags"],
                    scen["model_answer_points"],
                    now,
                ),
            )
            stats["scenarios_inserted"] += cur.rowcount

        await db.commit()

    return stats
