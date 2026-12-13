"""300 natural Marine Superintendent Interview Scenarios across all 10 Master Mariner duty sectors."""

from __future__ import annotations

from app.services.seed_scenarios_part1 import DOMAINS_PART_1
from app.services.seed_scenarios_part2 import DOMAINS_PART_2

INTERVIEW_DOMAINS: list[str] = [
    "1. Navigation, ECDIS/INS, Pilotage & COLREGs",
    "2. Container Stowage, Lashing, Reefer & Cargo Claims",
    "3. IMDG Code, Misdeclared Cargo & Container Fires",
    "4. Commercial Law, Charter-Party, LOI & General Average",
    "5. ISM Code, Overriding Authority & Safety Culture",
    "6. Port State Control (PSC), Flag, Class & Vetting",
    "7. MARPOL, CII, EU ETS, FuelEU & Ballast Water (BWM)",
    "8. Emergency Response, Crisis & Damage Control",
    "9. Crew Leadership, MLC 2006, Welfare & Discipline",
    "10. Cyber Security (MSC.428(98)), Drydock, PMS & Bunkers",
]

SHORT_DOMAIN_LABELS: dict[str, str] = {
    "1. Navigation, ECDIS/INS, Pilotage & COLREGs": "1. Navigation & COLREG",
    "2. Container Stowage, Lashing, Reefer & Cargo Claims": "2. Container & Lashing",
    "3. IMDG Code, Misdeclared Cargo & Container Fires": "3. IMDG & Fires",
    "4. Commercial Law, Charter-Party, LOI & General Average": "4. Commercial & Law",
    "5. ISM Code, Overriding Authority & Safety Culture": "5. ISM & Authority",
    "6. Port State Control (PSC), Flag, Class & Vetting": "6. PSC & Vetting",
    "7. MARPOL, CII, EU ETS, FuelEU & Ballast Water (BWM)": "7. MARPOL & CII",
    "8. Emergency Response, Crisis & Damage Control": "8. Emergency",
    "9. Crew Leadership, MLC 2006, Welfare & Discipline": "9. Crew & MLC",
    "10. Cyber Security (MSC.428(98)), Drydock, PMS & Bunkers": "10. Cyber & PMS",
}

_ANGLE_LABELS = [
    ("q1", "Operational Decision"),
    ("q2", "Stakeholder & Commercial Pushback"),
    ("q3", "Audit & Preventive Governance"),
]


def build_300_interview_scenarios() -> list[dict]:
    """Assemble 300 distinct, naturally phrased Marine Superintendent interview questions."""
    combined = {**DOMAINS_PART_1, **DOMAINS_PART_2}
    scenarios: list[dict] = []
    for domain in INTERVIEW_DOMAINS:
        for topic in combined[domain]:
            for q_key, angle_label in _ANGLE_LABELS:
                scenarios.append(
                    {
                        "domain": domain,
                        "subtopic": f"{topic['subtopic']} — {angle_label}",
                        "company_style": topic["company"],
                        "question_text": topic[q_key],
                        "what_superintendent_tests": topic["tests"],
                        "red_flags": topic["red_flags"],
                        "model_answer_points": topic["model"],
                    }
                )
    return scenarios


INTERVIEW_SCENARIOS_300 = build_300_interview_scenarios()
