"""Verification test suite for DB init, seeding, deduplication, SM-2, Gemini JSON parsing, and API endpoints."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import get_settings
from app.models import (
    CESBatchOutput,
    CES_CATEGORIES,
    PIBatchOutput,
    SuperintendentEvaluationOutput,
)
from app.services.deduplication import check_duplicate, normalize_text
from app.services.gemini_client import parse_structured_response, sanitize_svg
from app.services.pi_behavioral import score_pi_factors
from app.services.seed import seed_database
from app.services.spaced_repetition import update_sm2


@pytest.fixture()
def isolated_app(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Point DATABASE_PATH at a temporary SQLite file for isolated integration tests."""
    db_file = tmp_path / "test_mariner.db"
    monkeypatch.setenv("DATABASE_PATH", str(db_file))
    monkeypatch.setenv("GEMINI_API_KEY", "")
    get_settings.cache_clear()

    from app.main import app

    with TestClient(app) as client:
        yield client, db_file

    get_settings.cache_clear()


def test_seed_counts_and_idempotency(isolated_app):
    client, db_file = isolated_app
    # Startup already seeded; check dashboard stats
    resp = client.get("/api/dashboard-stats")
    assert resp.status_code == 200
    data = resp.json()
    assert data["ces_total"] >= 75
    assert data["pi_total"] >= 70
    assert data["star_total"] >= 203
    assert data["scenarios_total"] == 300

    # Re-running seed_database should insert 0 duplicates
    import asyncio
    second = asyncio.run(seed_database(db_path=db_file, force_if_empty_only=False))
    assert second["ces_inserted"] == 0
    assert second["pi_inserted"] == 0
    assert second["star_inserted"] == 0
    assert second["scenarios_inserted"] == 0


def test_deduplication_engine():
    existing = [
        normalize_text(
            "On an ultra-large container vessel transiting a narrow fairway at night, the primary ECDIS fails completely."
        )
    ]
    # Near-paraphrase duplicate
    dup_res = check_duplicate(
        "Q1. On an ultra-large container vessel transiting a narrow fairway at night the primary ECDIS fails completely!",
        existing,
    )
    assert dup_res.is_duplicate is True

    # Genuinely new question
    uniq_res = check_duplicate(
        "Under MARPOL Annex VI Regulation 28, what corrective plan is required after three consecutive D ratings for CII?",
        existing,
    )
    assert uniq_res.is_duplicate is False


def test_sm2_spaced_repetition():
    # Correct recall progresses 1d -> 6d -> ~15d
    s1 = update_sm2(
        is_correct=True, ease_factor=2.5, interval_days=0, repetitions=0, times_seen=0, times_wrong=0
    )
    assert s1.interval_days == 1 and s1.repetitions == 1

    s2 = update_sm2(
        is_correct=True, ease_factor=s1.ease_factor, interval_days=s1.interval_days, repetitions=s1.repetitions, times_seen=1, times_wrong=0
    )
    assert s2.interval_days == 6 and s2.repetitions == 2

    # Wrong answer resets interval to 1 day and increments times_wrong
    s3 = update_sm2(
        is_correct=False, ease_factor=s2.ease_factor, interval_days=s2.interval_days, repetitions=s2.repetitions, times_seen=2, times_wrong=0
    )
    assert s3.interval_days == 1 and s3.repetitions == 0 and s3.times_wrong == 1


def test_gemini_structured_json_parsing_and_svg_sanitization():
    ces_payload = {
        "questions": [
            {
                "category": CES_CATEGORIES[1],
                "question_text": "During deck lashing inspection, why must semi-automatic twistlocks never be mixed with opposite locking directions?",
                "options": [
                    "Mixed locking directions cause partial disengagement under racking loads.",
                    "It violates MARPOL Annex V.",
                    "It reduces main engine fuel efficiency.",
                    "It prevents reefer socket power supply."
                ],
                "correct_index": 0,
                "reference": "SOLAS Ch. VI Reg. 5; CSM",
                "explanation": "Consistent locking orientation ensures uniform shear/uplift restraint.",
                "trap_explanation": "Twistlocks do not affect MARPOL, main engine SFOC, or reefer power."
            }
        ]
    }
    mock_resp = SimpleNamespace(parsed=None, text=f"```json\n{json.dumps(ces_payload)}\n```")
    parsed_ces = parse_structured_response(mock_resp, CESBatchOutput)
    assert len(parsed_ces.questions) == 1
    assert parsed_ces.questions[0].correct_index == 0

    pi_payload = {
        "questions": [
            {
                "q_type": "abstract",
                "question_text": "Which shape comes next?",
                "visual_svg": "<svg viewBox='0 0 100 50'><script>alert(1)</script><circle cx='20' cy='25' r='10'/></svg>",
                "options": ["A", "B", "C", "D"],
                "correct_index": 2,
                "explanation": "Rotates 90 degrees clockwise."
            }
        ]
    }
    parsed_pi = parse_structured_response(SimpleNamespace(parsed=None, text=json.dumps(pi_payload)), PIBatchOutput)
    assert len(parsed_pi.questions) == 1
    clean_svg = sanitize_svg(parsed_pi.questions[0].visual_svg)
    assert clean_svg is not None and "<script" not in clean_svg

    eval_payload = {
        "score": 8,
        "strengths": ["Clear invocation of ISM 5.2", "Provided objective UKC margin"],
        "red_flags": ["Did not mention notifying P&I correspondent early"],
        "polished_answer": "I invoked ISM 5.2 overriding authority with documented tug and windage calculations to protect the ship and berth.",
        "follow_up_question": "What if the charterer threatens an off-hire claim?"
    }
    parsed_eval = parse_structured_response(
        SimpleNamespace(parsed=None, text=json.dumps(eval_payload)),
        SuperintendentEvaluationOutput,
    )
    assert parsed_eval.score == 8


def test_api_endpoints_end_to_end(isolated_app):
    client, _ = isolated_app

    # HTML pages return 200
    for route in ("/", "/ces-mock", "/ces-drill", "/pi-cognitive", "/pi-behavioral", "/superintendent", "/star-bank", "/question-bank"):
        r = client.get(route)
        assert r.status_code == 200, f"Failed page {route}"

    # CES Mock returns 65 weighted questions & submits cleanly
    mock_q = client.get("/api/ces/questions?mode=mock&limit=65").json()
    assert len(mock_q["questions"]) == 65
    assert mock_q["time_limit_seconds"] == 3900

    submit_ces = client.post(
        "/api/ces/submit",
        json={
            "mode": "ces_mock",
            "duration_seconds": 1200,
            "answers": [{"question_id": q["id"], "selected_index": 0} for q in mock_q["questions"]],
        },
    )
    assert submit_ces.status_code == 200
    ces_res = submit_ces.json()
    assert ces_res["total_questions"] == 65
    assert len(ces_res["review"]) == 65
    assert "trap_explanation" in ces_res["review"][0]
    assert "readiness_verdict" in ces_res

    storm = client.get("/api/ces/storm-scenario")
    assert storm.status_code == 200
    assert "question_text" in storm.json()["scenario"]

    # PI Stats & Focused Single-Type Drill
    pi_stats = client.get("/api/pi/stats")
    assert pi_stats.status_code == 200
    assert pi_stats.json()["total"] >= 70
    assert pi_stats.json()["abstract"] >= 20

    pi_abs = client.get("/api/pi/cognitive/start?count=15&q_type=abstract")
    assert pi_abs.status_code == 200
    assert len(pi_abs.json()["questions"]) == 15
    assert all(q["q_type"] == "abstract" for q in pi_abs.json()["questions"])

    # PI Cognitive returns 50 questions & submits cleanly
    pi_q = client.get("/api/pi/cognitive/start?count=50&q_type=mixed").json()
    assert len(pi_q["questions"]) == 50
    assert pi_q["time_limit_seconds"] == 720
    assert pi_q["negative_marking"] is False

    submit_pi = client.post(
        "/api/pi/cognitive/submit",
        json={
            "duration_seconds": 600,
            "answers": [
                {"question_id": q["id"], "selected_index": 0, "flagged": False, "time_spent_ms": 11000}
                for q in pi_q["questions"]
            ],
        },
    )
    assert submit_pi.status_code == 200
    pi_res = submit_pi.json()
    assert pi_res["total_questions"] == 50
    assert len(pi_res["breakdown"]) == 3
    assert "readiness_verdict" in pi_res

    # PI Behavioral deterministic fallback works without API key
    scores = score_pi_factors(["Assertive", "Decisive", "Precise", "Structured"])
    assert scores["Dominance"] >= 6
    beh = client.post(
        "/api/pi/behavioral/analyze",
        json={
            "self_adjectives": ["Assertive", "Decisive", "Precise", "Structured"],
            "expected_adjectives": ["Assertive", "Diplomatic", "Thorough", "Urgent"],
            "use_ai": False,
        },
    )
    assert beh.status_code == 200
    assert len(beh.json()["analysis"]["interview_talking_points"]) >= 3

    # STAR Story CRUD
    created = client.post(
        "/api/star",
        json={
            "title": "General Average Declaration After Main Engine Crankcase Failure",
            "tags": "General Average, Towage, Commercial",
            "vessel_context": "12,000 TEU · Mid-Atlantic",
            "situation": "Main engine bearing failure left vessel NUC 400 NM off Azores.",
            "task": "Secure ocean salvage tug and protect cargo interests.",
            "action": "Coordinated DPA, Class, P&I, and declared General Average with Lloyd's Form / salvage escrow.",
            "result": "Safely towed to Ponta Delgada with zero cargo loss.",
            "lesson_learned": "Early P&I and GA adjuster involvement prevents cargo hold-up.",
        },
    )
    assert created.status_code == 200
    story_id = created.json()["story"]["id"]

    listed = client.get("/api/star").json()
    assert any(s["id"] == story_id for s in listed["stories"])

    deleted = client.delete(f"/api/star/{story_id}")
    assert deleted.status_code == 200

    # 300-Scenario Interview Bank endpoints
    doms = client.get("/api/interview/domains").json()["domains"]
    assert len(doms) == 10
    assert sum(d["total"] for d in doms) == 300

    drawn = client.get("/api/interview/scenarios?random_one=true").json()["scenario"]
    assert drawn is not None
    assert not drawn["question_text"].startswith("[")
    assert "Scenario:" not in drawn["question_text"]

    all_scens = client.get("/api/interview/scenarios?limit=300").json()["scenarios"]
    assert len(all_scens) == 300
    assert all(not s["question_text"].startswith("[") and "Scenario:" not in s["question_text"] for s in all_scens)

    marked = client.post(f"/api/interview/scenarios/{drawn['id']}/mark", json={"score": 9})
    assert marked.status_code == 200
    assert marked.json()["score"] == 9

    # API key endpoint validates short keys cleanly without mutating real .env
    bad_key = client.post("/api/settings/api-key", json={"gemini_api_key": "short"})
    assert bad_key.status_code == 400


def test_batch_expand_route_deduplicates_before_insert(isolated_app, monkeypatch: pytest.MonkeyPatch):
    client, _ = isolated_app
    from app.models import CESGeneratedQuestion

    async def fake_generate_ces_batch(self, *, category, count, existing_sample_prompts=None, use_search_grounding=False):
        batch = CESBatchOutput(
            questions=[
                # Duplicate of an existing seed question
                CESGeneratedQuestion(
                    category=category,
                    question_text="What is the minimum required Metacentric Height (GM0) under the 2008 Intact Stability Code?",
                    options=["0.15 m", "0.50 m", "1.00 m", "2.00 m"],
                    correct_index=0,
                    reference="2008 IS Code Ch. 2.2",
                    explanation="Minimum GM0 is 0.15 m.",
                    trap_explanation="Higher values are not statutory minimums.",
                ),
                # Brand new unique question
                CESGeneratedQuestion(
                    category=category,
                    question_text="When conducting an emergency blackout steering gear test under SOLAS Ch. II-1 Reg. 29, within what maximum time must the auxiliary steering gear put the rudder over from 15° on one side to 15° on the other side at max service draft?",
                    options=[
                        "Not more than 60 seconds at 1/2 max ahead speed (or 7 knots, whichever is greater).",
                        "Not more than 10 seconds at full sea speed.",
                        "Not more than 5 minutes in harbor only.",
                        "Auxiliary steering gear has no timed angular rate requirement."
                    ],
                    correct_index=0,
                    reference="SOLAS Ch. II-1 Reg. 29.4",
                    explanation="SOLAS II-1/29.4 requires 15° to 15° within 60 seconds using auxiliary steering gear.",
                    trap_explanation="Main steering gear requires 35° to 30° within 28 seconds.",
                ),
                # Intra-batch duplicate of the new question above
                CESGeneratedQuestion(
                    category=category,
                    question_text="Q3. When conducting an emergency blackout steering gear test under SOLAS Ch. II-1 Reg. 29, within what maximum time must the auxiliary steering gear put the rudder over from 15° on one side to 15° on the other side at max service draft?",
                    options=["60s", "10s", "5m", "None"],
                    correct_index=0,
                    reference="SOLAS Ch. II-1 Reg. 29.4",
                    explanation="60 seconds.",
                    trap_explanation="28 seconds is main steering.",
                ),
            ]
        )
        return batch, False

    monkeypatch.setattr("app.services.gemini_client.GeminiService.generate_ces_batch", fake_generate_ces_batch)

    resp = client.post(
        "/api/ces/expand",
        json={
            "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
            "count": 15,
            "use_search_grounding": False,
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["generated_by_ai"] == 3
    assert body["inserted"] == 2  # Both unique vs seed, 3rd skipped as intra-batch duplicate
    assert body["duplicates_skipped"] == 1

