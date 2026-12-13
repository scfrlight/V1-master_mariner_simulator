"""Pydantic schemas and domain constants for Master Mariner Assessment & Interview Simulator."""

from __future__ import annotations

from typing import Literal, Optional
from pydantic import BaseModel, Field, field_validator


CES_CATEGORIES: list[str] = [
    "Navigation, Passage Planning, ECDIS/INS & COLREG",
    "Container Stowage, Lashing, CSM & Cargo Securing",
    "IMDG Code",
    "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
    "SOLAS, MARPOL, ISM, ISPS & MLC",
    "Emergency Response",
    "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
]

# Seagull CES Management Deck (Container Ship) approximate question distribution for a 65-question mock
CES_MOCK_WEIGHTS: dict[str, int] = {
    "Navigation, Passage Planning, ECDIS/INS & COLREG": 14,
    "Container Stowage, Lashing, CSM & Cargo Securing": 10,
    "IMDG Code": 8,
    "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water": 9,
    "SOLAS, MARPOL, ISM, ISPS & MLC": 10,
    "Emergency Response": 8,
    "Port State Control, Mooring/Anchoring, PMS & Engineering Basics": 6,
}

PI_TYPES: list[str] = ["numerical", "verbal", "abstract"]

COMPANY_PROFILES: dict[str, dict[str, str]] = {
    "Maersk-like Liner": {
        "label": "Maersk-like Global Liner",
        "focus": "Schedule integrity, decarbonization (CII/EU ETS/methanol readiness), strict SMS/LOTO compliance, psychological safety, and zero tolerance for commercial pressure overriding Master's safety authority.",
        "persona": "Senior Fleet Marine Superintendent at a Tier-1 Danish/Global Container Liner. Formal, data-driven, uncompromising on safety, compliance, and transparent reporting.",
        "stages": "1) Crewing/HR CoC & PLI/PI screening → 2) Technical Panel (Fleet Supt + Senior Master) → 3) Crisis/Safety Case Study → 4) Core Values & Leadership (Constant Care, Humility, Stop Work Authority).",
        "regional_nuance": "Copenhagen / Regional Ops: Heavy focus on Just Culture, near-miss transparency, Net-Zero decarbonization, and zero-ego coaching of multicultural crews.",
    },
    "MSC-like Operator": {
        "label": "MSC-like High-Tempo Operator",
        "focus": "High-frequency port turnarounds, container stowage/lashing integrity, pragmatic commercial problem-solving, tight bunker/CII management, and decisive command under schedule pressure.",
        "persona": "Fleet Marine Manager at a fast-paced Mediterranean/Global Container Carrier. Direct, practical, tests whether the Master can protect the ship without paralyzing operations.",
        "stages": "1) Manning Agency CoC & CES check → 2) Fleet Manager & Marine Supt operational grilling (turnarounds, lashing, heavy weather) → 3) Senior Fleet Director approval.",
        "regional_nuance": "Geneva / Sorrento / Global hubs: Expect rapid-fire pragmatic scenarios—protecting stack stability, reefer cargo, and bunkers while keeping port schedules moving.",
    },
    "Asian Ship Manager": {
        "label": "Asian 3rd-Party Ship Manager (Anglo-Eastern / BSM / Synergy)",
        "focus": "Zero-deficiency PSC track record (Tokyo/Paris MoU), strict OPEX & PMS budget control, multinational crew harmony, RightShip/charterer vetting, and watertight documentation.",
        "persona": "Technical & Marine Superintendent at a major Singapore/Hong Kong/Mumbai ship management house. Sharp on audit trails, ISM paperwork, crew discipline, and cost-effective compliance.",
        "stages": "1) HR/Crewing verification + CES/Marlins → 2) Detailed Technical & Statutory Panel (SOLAS/MARPOL/ISM rule numbers) → 3) Case Study (PSC detention / container fire) → 4) Fleet Director / MD.",
        "regional_nuance": "Mumbai/Chennai grill deep statutory rule numbers; Manila focuses heavily on crew welfare, retention, and interpersonal harmony; Hong Kong/Singapore focus on TMSA/vetting & OPEX.",
    },
    "Eastern Pacific (EPS)-like Operator": {
        "label": "Eastern Pacific (EPS)-like Tech Operator",
        "focus": "Digital fleet performance & telemetry, green retrofits (LNG/dual-fuel/ammonia readiness), zero-detention PSC discipline, proactive Near-Miss/RCA reporting, and commercial agility under strict safety.",
        "persona": "Senior Marine Superintendent at a Singapore-headquartered Tier-1 global operator like Eastern Pacific Shipping. Tech-forward, sharp on RCA, PMS, OPEX efficiency, and PI-aligned decisive command.",
        "stages": "1) HR Screening + PLI/PI Psychometrics → 2) Marine & Technical Panel (RCA, PMS, digital telemetry, dual-fuel safety) → 3) Scenario Assessment → 4) Fleet Management / Director.",
        "regional_nuance": "Singapore / Manila / Global hubs: Tests tech literacy, entrepreneurial speed, proactive Root Cause Analysis, and ability to enforce safety across diverse fleets.",
    },
    "European Owner": {
        "label": "European Tonnage Owner",
        "focus": "Long-term hull/machinery asset preservation, EU ETS & FuelEU Maritime exposure, charter-party disputes (speed/consumption, LOIs), MLC crew welfare, and owner-Master trust.",
        "persona": "Marine Director for a Hamburg/Oslo/Limassol container tonnage owner. Analytical, expects deep commercial + legal awareness (Hague-Visby, General Average, P&I) alongside seamanship.",
        "stages": "1) Crewing / Owner Rep screening → 2) Marine & Chartering Panel (LOI, GA, EU ETS, Off-Hire, Unsafe Port) → 3) Owner / Managing Director interview.",
        "regional_nuance": "Hamburg / Oslo / Limassol / Athens: Heavy scrutiny on Charter-Party protection, EU ETS MRV accuracy, P&I claims defense, and dry-dock steel/OPEX stewardship.",
    },
}


# ---------------------------------------------------------------------------
# Gemini Structured Output Schemas
# ---------------------------------------------------------------------------

class CESGeneratedQuestion(BaseModel):
    category: str = Field(description="Exact CES category name from the provided taxonomy.")
    question_text: str = Field(description="Realistic scenario-based Management-Level Container Ship Master CES question.")
    options: list[str] = Field(min_length=4, max_length=4, description="Exactly 4 concise answer options.")
    correct_index: int = Field(ge=0, le=3, description="Zero-based index (0-3) of the single correct option.")
    reference: str = Field(description="Exact IMO convention, code, or regulation reference (e.g. 'SOLAS Ch. V Reg. 34-1', 'IMDG Code 7.1.4.4').")
    explanation: str = Field(description="Clear explanation of why the correct option is right.")
    trap_explanation: str = Field(description="Detailed explanation of why the distractors are wrong or common traps.")

    @field_validator("options")
    @classmethod
    def check_options_non_empty(cls, v: list[str]) -> list[str]:
        if len(v) != 4 or any(not opt.strip() for opt in v):
            raise ValueError("Must have exactly 4 non-empty options.")
        return [opt.strip() for opt in v]


class CESBatchOutput(BaseModel):
    questions: list[CESGeneratedQuestion]


class PIGeneratedQuestion(BaseModel):
    q_type: Literal["numerical", "verbal", "abstract"] = Field(
        description="Question type: numerical, verbal, or abstract."
    )
    question_text: str = Field(description="Concise PI Learning Indicator (LI) style cognitive question solvable in ~14 seconds.")
    visual_svg: Optional[str] = Field(
        default=None,
        description="For abstract/pattern questions ONLY: a clean self-contained <svg viewBox='0 0 360 120' ...>...</svg> showing the pattern/matrix/shapes using stroke='#e2e8f0' or '#38bdf8'. Null for numerical/verbal.",
    )
    options: list[str] = Field(min_length=4, max_length=5, description="4 or 5 concise answer choices.")
    correct_index: int = Field(ge=0, le=4, description="Zero-based index of the single correct option.")
    explanation: str = Field(description="Short step-by-step mental shortcut / solution.")

    @field_validator("correct_index")
    @classmethod
    def validate_correct_index(cls, v: int, info) -> int:
        opts = info.data.get("options") or []
        if opts and v >= len(opts):
            raise ValueError("correct_index out of range for options.")
        return v


class PIBatchOutput(BaseModel):
    questions: list[PIGeneratedQuestion]


class PIBehavioralFactor(BaseModel):
    score: int = Field(ge=1, le=10)
    label: str
    interpretation: str


class PIBehavioralAnalysisOutput(BaseModel):
    profile_archetype: str = Field(description="e.g. 'Captain / Strategist' or 'Driver / Analyzer' aligned with PI patterns.")
    summary: str = Field(description="Concise executive synthesis of the Master Mariner's natural vs expected profile.")
    factor_insights: dict[str, str] = Field(
        description="Keys: Dominance, Extraversion, Patience, Formality with concise command-relevant analysis."
    )
    energy_drain_risks: list[str] = Field(
        description="Gaps between Self-Concept and Expected-by-Others that could cause stress/burnout."
    )
    shipboard_strengths: list[str] = Field(description="How this profile excels in container ship command.")
    interview_talking_points: list[str] = Field(
        description="4-5 authentic, non-faked interview talking points linking natural PI traits to company expectations."
    )


class SuperintendentEvaluationOutput(BaseModel):
    score: int = Field(ge=1, le=10, description="Score out of 10 from a strict Marine Superintendent.")
    strengths: list[str] = Field(description="2-3 concrete strengths in the Master's response.")
    red_flags: list[str] = Field(description="2-3 doubts, missing legal/technical points, or red flags a Superintendent would probe.")
    polished_answer: str = Field(description="Polished spoken model answer <= 150 words in confident first-person Master Mariner voice.")
    follow_up_question: str = Field(description="One sharp, probing follow-up question from the Superintendent.")


# ---------------------------------------------------------------------------
# API Request / Response Schemas
# ---------------------------------------------------------------------------

class CESSubmissionItem(BaseModel):
    question_id: int
    selected_index: Optional[int] = None


class CESSubmitRequest(BaseModel):
    mode: Literal["ces_mock", "ces_drill"]
    category: Optional[str] = None
    duration_seconds: int = 0
    answers: list[CESSubmissionItem]


class CESExpandRequest(BaseModel):
    category: str
    count: int = Field(default=15, ge=5, le=20)
    use_search_grounding: bool = False


class PISubmissionItem(BaseModel):
    question_id: int
    selected_index: Optional[int] = None
    flagged: bool = False
    time_spent_ms: int = 0


class PISubmitRequest(BaseModel):
    duration_seconds: int = 0
    answers: list[PISubmissionItem]


class PIExpandRequest(BaseModel):
    q_type: Literal["mixed", "numerical", "verbal", "abstract"] = "mixed"
    count: int = Field(default=15, ge=5, le=20)


class PIBehavioralRequest(BaseModel):
    self_adjectives: list[str]
    expected_adjectives: list[str]
    use_ai: bool = True


class StarStoryCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    tags: str = ""
    vessel_context: str = ""
    situation: str = Field(min_length=10)
    task: str = Field(min_length=5)
    action: str = Field(min_length=10)
    result: str = Field(min_length=5)
    lesson_learned: str = Field(min_length=5)


class StarStoryUpdate(StarStoryCreate):
    pass


class InterviewStartRequest(BaseModel):
    company_profile: str
    focus_topic: str = "Mixed Executive Grilling"
    include_star_stories: bool = True
    language: Literal["en", "ru"] = "en"


class InterviewMessageItem(BaseModel):
    role: Literal["superintendent", "candidate"]
    content: str


class InterviewReplyRequest(BaseModel):
    company_profile: str
    focus_topic: str = "Mixed Executive Grilling"
    include_star_stories: bool = True
    language: Literal["en", "ru"] = "en"
    history: list[InterviewMessageItem]
    user_answer: str = Field(min_length=5)
    save_session: bool = False
