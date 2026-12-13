"""SM-2 Spaced Repetition scheduler for CES question mastery."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass
class SM2State:
    ease_factor: float
    interval_days: int
    repetitions: int
    next_review_date: str
    times_seen: int
    times_wrong: int


def update_sm2(
    *,
    is_correct: bool,
    ease_factor: float,
    interval_days: int,
    repetitions: int,
    times_seen: int,
    times_wrong: int,
    now: datetime | None = None,
) -> SM2State:
    """
    Update SM-2 parameters after a single quiz attempt.

    Quality mapping for MCQ:
      - Correct answer -> quality = 4 (confident recall)
      - Wrong answer   -> quality = 1 (lapse -> reset interval to 1 day)
    """
    current_time = now or datetime.now(timezone.utc)
    quality = 4 if is_correct else 1

    new_seen = times_seen + 1
    new_wrong = times_wrong + (0 if is_correct else 1)

    if quality < 3:
        new_repetitions = 0
        new_interval = 1
    else:
        if repetitions == 0:
            new_interval = 1
        elif repetitions == 1:
            new_interval = 6
        else:
            new_interval = max(1, round(interval_days * ease_factor))
        new_repetitions = repetitions + 1

    new_ef = ease_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
    if new_ef < 1.3:
        new_ef = 1.3

    next_date = (current_time + timedelta(days=new_interval)).isoformat()

    return SM2State(
        ease_factor=round(new_ef, 4),
        interval_days=new_interval,
        repetitions=new_repetitions,
        next_review_date=next_date,
        times_seen=new_seen,
        times_wrong=new_wrong,
    )
