"""Predictive Index (PI) Behavioral 4-factor adjective checklist and scoring mapper."""

from __future__ import annotations

from typing import Dict, List


# 36 workplace behavioral adjectives mapped to PI factors:
# A = Dominance (Drive/Control), B = Extraversion (Social/Influence),
# C = Patience (Steadiness/Pace), D = Formality (Precision/Rules)
# Values indicate positive (+1) or negative (-1) contribution when checked.
PI_ADJECTIVES: List[dict] = [
    {"word": "Assertive", "factor": "Dominance", "polarity": 1, "hint": "Takes charge decisively"},
    {"word": "Competitive", "factor": "Dominance", "polarity": 1, "hint": "Driven to win and outperform"},
    {"word": "Independent", "factor": "Dominance", "polarity": 1, "hint": "Self-reliant decision maker"},
    {"word": "Commanding", "factor": "Dominance", "polarity": 1, "hint": "Natural authority on bridge"},
    {"word": "Venturesome", "factor": "Dominance", "polarity": 1, "hint": "Willing to make tough calls"},
    {"word": "Decisive", "factor": "Dominance", "polarity": 1, "hint": "Acts quickly under ambiguity"},
    {"word": "Accommodating", "factor": "Dominance", "polarity": -1, "hint": "Defers readily to others"},
    {"word": "Cooperative", "factor": "Dominance", "polarity": -1, "hint": "Prioritizes consensus over control"},
    {"word": "Modest", "factor": "Dominance", "polarity": -1, "hint": "Low desire for personal status"},

    {"word": "Persuasive", "factor": "Extraversion", "polarity": 1, "hint": "Influences pilots/agents/crew"},
    {"word": "Sociable", "factor": "Extraversion", "polarity": 1, "hint": "Energized by team interaction"},
    {"word": "Enthusiastic", "factor": "Extraversion", "polarity": 1, "hint": "Expressive motivator"},
    {"word": "Communicative", "factor": "Extraversion", "polarity": 1, "hint": "Open, frequent briefing style"},
    {"word": "Diplomatic", "factor": "Extraversion", "polarity": 1, "hint": "Tactful with PSC & stakeholders"},
    {"word": "Collaborative", "factor": "Extraversion", "polarity": 1, "hint": "Builds bridge-engine synergy"},
    {"word": "Reserved", "factor": "Extraversion", "polarity": -1, "hint": "Reflective, speaks selectively"},
    {"word": "Analytical", "factor": "Extraversion", "polarity": -1, "hint": "Data-first over small talk"},
    {"word": "Introspective", "factor": "Extraversion", "polarity": -1, "hint": "Processes problems internally"},

    {"word": "Patient", "factor": "Patience", "polarity": 1, "hint": "Calm in prolonged waits/fog"},
    {"word": "Steady", "factor": "Patience", "polarity": 1, "hint": "Consistent tempo under pressure"},
    {"word": "Composed", "factor": "Patience", "polarity": 1, "hint": "Unflappable in emergencies"},
    {"word": "Methodical", "factor": "Patience", "polarity": 1, "hint": "Sequential, step-by-step"},
    {"word": "Deliberate", "factor": "Patience", "polarity": 1, "hint": "Measures twice, executes once"},
    {"word": "Loyal", "factor": "Patience", "polarity": 1, "hint": "Long-term fleet commitment"},
    {"word": "Urgent", "factor": "Patience", "polarity": -1, "hint": "High pace, dislikes delays"},
    {"word": "Restless", "factor": "Patience", "polarity": -1, "hint": "Pushes rapid turnaround"},
    {"word": "Multitasking", "factor": "Patience", "polarity": -1, "hint": "Handles simultaneous tasks fast"},

    {"word": "Precise", "factor": "Formality", "polarity": 1, "hint": "Exact checklists & UKC margins"},
    {"word": "Conscientious", "factor": "Formality", "polarity": 1, "hint": "Strict ISM/SOLAS adherence"},
    {"word": "Thorough", "factor": "Formality", "polarity": 1, "hint": "Leaves zero gaps in audits"},
    {"word": "Cautious", "factor": "Formality", "polarity": 1, "hint": "Risk-averse on safety margins"},
    {"word": "Structured", "factor": "Formality", "polarity": 1, "hint": "Relies on SOPs & documentation"},
    {"word": "Detail-oriented", "factor": "Formality", "polarity": 1, "hint": "Catches manifest/lashing errors"},
    {"word": "Flexible", "factor": "Formality", "polarity": -1, "hint": "Adapts freely beyond rigid script"},
    {"word": "Informal", "factor": "Formality", "polarity": -1, "hint": "Practical over bureaucratic"},
    {"word": "Improvisational", "factor": "Formality", "polarity": -1, "hint": "Thinks outside standard checklists"},
]

_ADJ_LOOKUP: Dict[str, dict] = {item["word"].lower(): item for item in PI_ADJECTIVES}


def score_pi_factors(selected_words: List[str]) -> Dict[str, int]:
    """Compute normalized 1..10 scores for Dominance, Extraversion, Patience, Formality."""
    raw = {"Dominance": 5.0, "Extraversion": 5.0, "Patience": 5.0, "Formality": 5.0}
    for w in selected_words:
        meta = _ADJ_LOOKUP.get(w.strip().lower())
        if not meta:
            continue
        delta = 0.85 if meta["polarity"] > 0 else -1.1
        raw[meta["factor"]] += delta

    return {k: max(1, min(10, round(v))) for k, v in raw.items()}


def build_local_behavioral_fallback(
    self_scores: Dict[str, int], expected_scores: Dict[str, int]
) -> dict:
    """Deterministic local Master Mariner PI analysis when AI is offline or unconfigured."""
    a, b, c, d = (
        self_scores["Dominance"],
        self_scores["Extraversion"],
        self_scores["Patience"],
        self_scores["Formality"],
    )

    if a >= 7 and d >= 7:
        archetype = "Commanding Strategist (High-A / High-D)"
    elif a >= 7 and b >= 6:
        archetype = "Decisive Captain & Leader (High-A / High-B)"
    elif d >= 7 and c >= 6:
        archetype = "Methodical Compliance Master (High-C / High-D)"
    else:
        archetype = "Balanced Operational Commander"

    gaps = []
    for factor in ("Dominance", "Extraversion", "Patience", "Formality"):
        diff = expected_scores[factor] - self_scores[factor]
        if abs(diff) >= 2:
            direction = "flexing UP" if diff > 0 else "holding BACK"
            gaps.append(
                f"{factor}: Role expectation ({expected_scores[factor]}/10) vs. natural ({self_scores[factor]}/10) — "
                f"you are {direction} by {abs(diff)} points, which can consume cognitive energy during intense port turnarounds."
            )
    if not gaps:
        gaps.append("Strong alignment between your natural behavioral wiring and perceived fleet expectations (low adaptation fatigue).")

    def _desc(val: int, high: str, low: str) -> str:
        if val >= 7:
            return f"High ({val}/10): {high}"
        if val <= 4:
            return f"Low ({val}/10): {low}"
        return f"Situational ({val}/10): Balances {high.lower()} with {low.lower()}."

    return {
        "profile_archetype": archetype,
        "summary": (
            f"Your self-concept centers on Dominance {a}/10, Extraversion {b}/10, Patience {c}/10, and Formality {d}/10. "
            "This reflects an experienced Master Mariner comfortable balancing command accountability with structured maritime compliance."
        ),
        "factor_insights": {
            "Dominance": _desc(a, "Takes decisive command ownership and stands firm on ISM Overriding Authority.", "Prefers collaborative consensus and delegates smoothly."),
            "Extraversion": _desc(b, "Engages proactively with pilots, charterers, and multinational crews.", "Measured, thoughtful communicator who avoids unnecessary noise."),
            "Patience": _desc(c, "Maintains steady composure in fog, delays, and long ocean transits.", "Drives urgency and keeps tight liner turnaround momentum."),
            "Formality": _desc(d, "Rigorous adherence to ECDIS/CSM/SOLAS verification and zero-defect PSC standards.", "Pragmatic problem-solver focused on operational outcomes over red tape."),
        },
        "energy_drain_risks": gaps,
        "shipboard_strengths": [
            "Clear command presence during Master-Pilot exchanges and emergency muster leadership.",
            "Disciplined protection of safety margins (UKC, CSM stack weights, IMDG segregation) under commercial pressure.",
            "Consistent operational habits suited to ultra-large container ship turnarounds.",
        ],
        "interview_talking_points": [
            f"Command Authority: 'My natural Dominance ({a}/10) means I take clear ownership of safety-critical calls—such as aborting an unsafe approach—while listening objectively to Chief Officer and Pilot inputs.'",
            f"Regulatory Rigor: 'With Formality at {d}/10, I treat the SMS, CSM, and PSC checklists as protective guardrails rather than paperwork.'",
            f"Stakeholder Alignment: 'When interacting with terminals and shore superintendents, I flex my communication style deliberately so technical risks are framed in clear operational numbers.'",
            f"Tempo & Composure: 'My Patience score ({c}/10) keeps bridge teams calm during emergencies while sustaining urgency during 18-hour container port calls.'",
        ],
    }
