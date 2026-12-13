"""Async SQLite database management and schema initialization."""

from __future__ import annotations

from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import AsyncIterator, Optional

import aiosqlite

from app.config import get_settings


SCHEMA_SQL = """
PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;

CREATE TABLE IF NOT EXISTS questions_ces (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    question_text TEXT NOT NULL,
    normalized_text TEXT NOT NULL UNIQUE,
    visual_svg TEXT,
    options_json TEXT NOT NULL,
    correct_index INTEGER NOT NULL CHECK (correct_index >= 0 AND correct_index <= 3),
    reference TEXT NOT NULL,
    explanation TEXT NOT NULL,
    trap_explanation TEXT NOT NULL,
    difficulty TEXT NOT NULL DEFAULT 'Management',
    source TEXT NOT NULL DEFAULT 'seed',
    times_seen INTEGER NOT NULL DEFAULT 0,
    times_wrong INTEGER NOT NULL DEFAULT 0,
    ease_factor REAL NOT NULL DEFAULT 2.5,
    interval_days INTEGER NOT NULL DEFAULT 0,
    repetitions INTEGER NOT NULL DEFAULT 0,
    next_review_date TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_ces_category ON questions_ces(category);
CREATE INDEX IF NOT EXISTS idx_ces_review ON questions_ces(next_review_date);

CREATE TABLE IF NOT EXISTS questions_pi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    q_type TEXT NOT NULL CHECK (q_type IN ('numerical', 'verbal', 'abstract')),
    question_text TEXT NOT NULL,
    normalized_text TEXT NOT NULL UNIQUE,
    visual_svg TEXT,
    options_json TEXT NOT NULL,
    correct_index INTEGER NOT NULL CHECK (correct_index >= 0 AND correct_index <= 4),
    explanation TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT 'seed',
    times_seen INTEGER NOT NULL DEFAULT 0,
    times_wrong INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_pi_type ON questions_pi(q_type);

CREATE TABLE IF NOT EXISTS star_stories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    tags TEXT NOT NULL DEFAULT '',
    vessel_context TEXT NOT NULL DEFAULT '',
    situation TEXT NOT NULL,
    task TEXT NOT NULL,
    action TEXT NOT NULL,
    result TEXT NOT NULL,
    lesson_learned TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS test_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    module TEXT NOT NULL,
    title TEXT NOT NULL,
    score_pct REAL,
    total_questions INTEGER NOT NULL DEFAULT 0,
    correct_count INTEGER NOT NULL DEFAULT 0,
    duration_seconds INTEGER NOT NULL DEFAULT 0,
    details_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_sessions_module ON test_sessions(module);

CREATE TABLE IF NOT EXISTS api_usage (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usage_date TEXT NOT NULL UNIQUE,
    requests_count INTEGER NOT NULL DEFAULT 0,
    success_count INTEGER NOT NULL DEFAULT 0,
    error_429_count INTEGER NOT NULL DEFAULT 0,
    questions_generated INTEGER NOT NULL DEFAULT 0,
    last_request_at TEXT
);

CREATE TABLE IF NOT EXISTS interview_scenarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    domain TEXT NOT NULL,
    subtopic TEXT NOT NULL,
    company_style TEXT NOT NULL,
    question_text TEXT NOT NULL,
    normalized_text TEXT NOT NULL UNIQUE,
    what_superintendent_tests TEXT NOT NULL,
    red_flags TEXT NOT NULL,
    model_answer_points TEXT NOT NULL,
    times_practiced INTEGER NOT NULL DEFAULT 0,
    last_score INTEGER,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_scenarios_domain ON interview_scenarios(domain);
"""


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def utc_today_str() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


async def init_db(db_path: Optional[Path] = None) -> Path:
    """Initialize database file and create all required tables."""
    resolved = db_path or get_settings().resolved_db_path
    resolved.parent.mkdir(parents=True, exist_ok=True)
    async with aiosqlite.connect(resolved) as db:
        await db.executescript(SCHEMA_SQL)
        # Lightweight forward migration for existing DBs lacking visual_svg
        cur = await db.execute("PRAGMA table_info(questions_ces)")
        cols = {row[1] for row in await cur.fetchall()}
        if "visual_svg" not in cols:
            await db.execute("ALTER TABLE questions_ces ADD COLUMN visual_svg TEXT")
        await db.commit()
    return resolved


@asynccontextmanager
async def get_db(db_path: Optional[Path] = None) -> AsyncIterator[aiosqlite.Connection]:
    """Yield an aiosqlite connection configured with Row factory."""
    resolved = db_path or get_settings().resolved_db_path
    conn = await aiosqlite.connect(resolved)
    conn.row_factory = aiosqlite.Row
    try:
        yield conn
    finally:
        await conn.close()


async def get_today_usage(conn: aiosqlite.Connection) -> dict:
    """Fetch today's API usage record, creating a zeroed row if needed."""
    today = utc_today_str()
    cursor = await conn.execute(
        "SELECT usage_date, requests_count, success_count, error_429_count, questions_generated, last_request_at "
        "FROM api_usage WHERE usage_date = ?",
        (today,),
    )
    row = await cursor.fetchone()
    if row is None:
        await conn.execute(
            "INSERT OR IGNORE INTO api_usage (usage_date, requests_count, success_count, error_429_count, questions_generated) "
            "VALUES (?, 0, 0, 0, 0)",
            (today,),
        )
        await conn.commit()
        return {
            "usage_date": today,
            "requests_count": 0,
            "success_count": 0,
            "error_429_count": 0,
            "questions_generated": 0,
            "last_request_at": None,
        }
    return dict(row)


async def record_api_usage(
    conn: aiosqlite.Connection,
    *,
    requests_delta: int = 1,
    success_delta: int = 0,
    error_429_delta: int = 0,
    questions_delta: int = 0,
) -> None:
    """Atomically increment today's API usage counters."""
    today = utc_today_str()
    now = utc_now_iso()
    await conn.execute(
        """
        INSERT INTO api_usage (usage_date, requests_count, success_count, error_429_count, questions_generated, last_request_at)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(usage_date) DO UPDATE SET
            requests_count = requests_count + excluded.requests_count,
            success_count = success_count + excluded.success_count,
            error_429_count = error_429_count + excluded.error_429_count,
            questions_generated = questions_generated + excluded.questions_generated,
            last_request_at = excluded.last_request_at
        """,
        (today, requests_delta, success_delta, error_429_delta, questions_delta, now),
    )
    await conn.commit()
