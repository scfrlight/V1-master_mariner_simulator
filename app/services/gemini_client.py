"""Google Gemini API client with free-tier rate-limit protection, exponential backoff,
structured JSON parsing, and daily usage tracking."""

from __future__ import annotations

import asyncio
import json
import logging
import re
from typing import Any, Optional, Type, TypeVar

from google import genai
from google.genai import errors as genai_errors
from google.genai import types
from pydantic import BaseModel

from app.config import get_settings
from app.database import get_db, record_api_usage
from app.models import (
    CESBatchOutput,
    CES_CATEGORIES,
    COMPANY_PROFILES,
    PIBatchOutput,
    PIBehavioralAnalysisOutput,
    SuperintendentEvaluationOutput,
)

logger = logging.getLogger(__name__)

T = TypeVar("T", bound=BaseModel)


class GeminiConfigError(RuntimeError):
    """Raised when GEMINI_API_KEY is missing or invalid."""


class GeminiRateLimitError(RuntimeError):
    """Raised when 429 Resource Exhausted persists after retries."""


def _is_429_error(exc: Exception) -> bool:
    msg = str(exc).lower()
    if "429" in msg or "resource_exhausted" in msg or "rate limit" in msg or "quota" in msg:
        return True
    code = getattr(exc, "code", None) or getattr(exc, "status_code", None)
    return code == 429


def _is_tools_schema_unsupported(exc: Exception) -> bool:
    msg = str(exc).lower()
    return "invalid_argument" in msg or ("tool" in msg and "schema" in msg) or ("search" in msg and "json" in msg)


def sanitize_svg(svg_text: Optional[str]) -> Optional[str]:
    """Strip unsafe tags from AI-generated SVG snippets while keeping clean vector markup."""
    if not svg_text:
        return None
    cleaned = svg_text.strip()
    if "<svg" not in cleaned.lower():
        return None
    cleaned = re.sub(r"<script[\s\S]*?</script>", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\son\w+\s*=\s*['\"][^'\"]*['\"]", "", cleaned, flags=re.IGNORECASE)
    return cleaned


def parse_structured_response(response: Any, schema_cls: Type[T]) -> T:
    """
    Robustly parse Gemini response into a Pydantic schema.
    Checks response.parsed first, then falls back to JSON extraction from response.text.
    """
    parsed = getattr(response, "parsed", None)
    if parsed is not None:
        if isinstance(parsed, schema_cls):
            return parsed
        return schema_cls.model_validate(parsed)

    raw_text = (getattr(response, "text", None) or "").strip()
    if not raw_text:
        raise ValueError("Gemini returned an empty response.")

    # Strip accidental markdown code fences if present
    if raw_text.startswith("```"):
        raw_text = re.sub(r"^```(?:json)?\s*", "", raw_text)
        raw_text = re.sub(r"\s*```$", "", raw_text)

    data = json.loads(raw_text)
    return schema_cls.model_validate(data)


class GeminiService:
    """Wrapper around google-genai SDK with batch generation, backoff retries, and usage tracking."""

    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None) -> None:
        settings = get_settings()
        self.api_key = (api_key if api_key is not None else settings.gemini_api_key).strip()
        self.model = (model or settings.gemini_model).strip()
        self._client: Optional[genai.Client] = None

    def _get_client(self) -> genai.Client:
        if not self.api_key or self.api_key == "your_google_ai_studio_api_key_here":
            raise GeminiConfigError(
                "GEMINI_API_KEY is not configured. Copy .env.example to .env and add your Google AI Studio Free API key."
            )
        if self._client is None:
            self._client = genai.Client(api_key=self.api_key)
        return self._client

    async def _call_with_retry(
        self,
        *,
        contents: str,
        schema_cls: Optional[Type[T]] = None,
        system_instruction: Optional[str] = None,
        temperature: float = 0.3,
        use_search_grounding: bool = False,
        max_retries: int = 3,
    ) -> tuple[Any, bool]:
        """
        Execute Gemini generate_content with exponential backoff for 429 Resource Exhausted.
        Returns (response, grounding_used).
        """
        client = self._get_client()
        grounding_used = use_search_grounding

        def _build_config(enable_grounding: bool) -> types.GenerateContentConfig:
            kwargs: dict[str, Any] = {"temperature": temperature}
            if system_instruction:
                kwargs["system_instruction"] = system_instruction
            if schema_cls is not None:
                kwargs["response_mime_type"] = "application/json"
                kwargs["response_schema"] = schema_cls
            if enable_grounding:
                kwargs["tools"] = [types.Tool(google_search=types.GoogleSearch())]
            return types.GenerateContentConfig(**kwargs)

        backoff_seconds = 2.0
        for attempt in range(max_retries + 1):
            config = _build_config(grounding_used)
            try:
                response = await asyncio.to_thread(
                    client.models.generate_content,
                    model=self.model,
                    contents=contents,
                    config=config,
                )
                async with get_db() as db:
                    await record_api_usage(db, requests_delta=1, success_delta=1)
                return response, grounding_used

            except Exception as exc:
                if grounding_used and _is_tools_schema_unsupported(exc):
                    logger.warning(
                        "Model %s rejected search grounding + structured schema; retrying without grounding.",
                        self.model,
                    )
                    grounding_used = False
                    async with get_db() as db:
                        await record_api_usage(db, requests_delta=1)
                    continue

                if _is_429_error(exc):
                    async with get_db() as db:
                        await record_api_usage(db, requests_delta=1, error_429_delta=1)
                    if attempt < max_retries:
                        logger.warning("Gemini 429 rate limit hit; retrying in %.1fs...", backoff_seconds)
                        await asyncio.sleep(backoff_seconds)
                        backoff_seconds *= 2.0
                        continue
                    raise GeminiRateLimitError(
                        "Google AI Studio Free Tier rate limit (429 Resource Exhausted) persisted after retries. "
                        "Wait 60 seconds or check your daily quota."
                    ) from exc

                async with get_db() as db:
                    await record_api_usage(db, requests_delta=1)
                if isinstance(exc, genai_errors.APIError):
                    raise RuntimeError(f"Gemini API error: {exc}") from exc
                raise

        raise GeminiRateLimitError("Exhausted retries on Gemini API.")

    async def generate_ces_batch(
        self,
        *,
        category: str,
        count: int = 15,
        existing_sample_prompts: list[str] | None = None,
        use_search_grounding: bool = False,
    ) -> tuple[CESBatchOutput, bool]:
        """Generate 15-20 CES Management-Level Container Ship questions in a single API call."""
        if category not in CES_CATEGORIES:
            raise ValueError(f"Unknown CES category: {category}")

        avoid_block = ""
        if existing_sample_prompts:
            sample = "\n".join(f"- {q[:120]}" for q in existing_sample_prompts[:25])
            avoid_block = f"\nAvoid repeating or paraphrasing these existing questions:\n{sample}\n"

        grounding_note = (
            "Use Google Search grounding to verify any recent 2024-2026 IMO amendments (CII/SEEMP, EU ETS, FuelEU Maritime, IMDG 41-22/42-24, BWM MEPC.369(80))."
            if use_search_grounding
            else ""
        )

        prompt = f"""Generate exactly {count} challenging, realistic Seagull CES (Crew Evaluation System) multiple-choice questions at **Management Level — Deck — Container Ship Master (14 years command)**.

Target Category (use this EXACT string for every question's `category` field):
"{category}"

Requirements for EVERY question:
1. Scenario-driven and tailored to large/ultra-large container ships (stack weights, lashing bridges, parametric rolling, ECDIS/INS, IMDG misdeclared cargo, CII/EU ETS, PSC detentions, ISM overriding authority, etc.).
2. Exactly 4 plausible, distinct options (only 1 strictly correct; 3 realistic distractors reflecting common bridge/command traps).
3. Cite an exact, accurate maritime convention/code reference (e.g., "SOLAS Ch. V Reg. 34", "IMDG Code 7.2.4", "MARPOL Annex VI Reg. 28", "COLREG Rule 19(d)").
4. Provide a clear `explanation` AND a `trap_explanation` explaining why the 3 distractors are wrong.
{grounding_note}
{avoid_block}"""

        response, grounded = await self._call_with_retry(
            contents=prompt,
            schema_cls=CESBatchOutput,
            system_instruction="You are a Senior Maritime Examiner and Master Mariner creating authentic Management-Level Container Ship CES questions.",
            temperature=0.35,
            use_search_grounding=use_search_grounding,
        )
        batch = parse_structured_response(response, CESBatchOutput)
        # Enforce exact category label
        for q in batch.questions:
            q.category = category
        return batch, grounded

    async def generate_pi_batch(
        self,
        *,
        q_type: str = "mixed",
        count: int = 15,
        existing_sample_prompts: list[str] | None = None,
    ) -> PIBatchOutput:
        """Generate 15-20 PI Cognitive (Learning Indicator) questions in one API call."""
        type_instruction = (
            "Distribute evenly across 'numerical', 'verbal', and 'abstract'."
            if q_type == "mixed"
            else f"Generate ALL questions with q_type='{q_type}'."
        )
        avoid_block = ""
        if existing_sample_prompts:
            sample = "\n".join(f"- {q[:100]}" for q in existing_sample_prompts[:20])
            avoid_block = f"\nDo NOT duplicate these existing questions:\n{sample}\n"

        prompt = f"""Generate exactly {count} Predictive Index (PI Learning Indicator / Cognitive Assessment) speed-reasoning questions designed to be solved in ~14 seconds each.

{type_instruction}

Rules by type:
- numerical: percentages, ratios, fuel/speed word problems, fraction comparison, number series. Clean exact mental arithmetic.
- verbal: analogies (A is to B as C is to ?), concise syllogisms/logic deductions, opposites/synonyms, odd-word-out.
- abstract: geometric sequence or matrix pattern reasoning. For EVERY 'abstract' question, include a clean self-contained inline SVG string in `visual_svg` (`<svg viewBox="0 0 360 108" class="w-full max-w-md h-auto mx-auto" xmlns="http://www.w3.org/2000/svg">...</svg>`) using dark-theme-visible colors (#38bdf8, #f59e0b, #34d399, #e2e8f0) and #0f172a box backgrounds. Set `visual_svg` to null for numerical/verbal.
- Provide 4 concise options and exact `correct_index` (0-3) plus a brief 1-sentence `explanation`.
{avoid_block}"""

        response, _ = await self._call_with_retry(
            contents=prompt,
            schema_cls=PIBatchOutput,
            system_instruction="You are a Psychometric Assessment Designer creating authentic PI Learning Indicator items with exact math/logic.",
            temperature=0.35,
        )
        batch = parse_structured_response(response, PIBatchOutput)
        for q in batch.questions:
            if q.q_type == "abstract":
                q.visual_svg = sanitize_svg(q.visual_svg)
            else:
                q.visual_svg = None
        return batch

    async def analyze_pi_behavioral(
        self,
        *,
        self_scores: dict[str, int],
        expected_scores: dict[str, int],
        self_adjectives: list[str],
        expected_adjectives: list[str],
    ) -> PIBehavioralAnalysisOutput:
        """Analyze PI 4-factor behavioral profile for a Container Ship Master in one API call."""
        prompt = f"""Analyze this Predictive Index (PI) Behavioral Assessment result for a Container Ship Master with 14 years in command.

Self-Concept Factor Scores (1-10 scale):
- Dominance (A): {self_scores['Dominance']}
- Extraversion (B): {self_scores['Extraversion']}
- Patience (C): {self_scores['Patience']}
- Formality (D): {self_scores['Formality']}
Selected Self-Concept Adjectives: {', '.join(self_adjectives)}

Expected-by-Others (Role Adaptation) Scores (1-10 scale):
- Dominance (A): {expected_scores['Dominance']}
- Extraversion (B): {expected_scores['Extraversion']}
- Patience (C): {expected_scores['Patience']}
- Formality (D): {expected_scores['Formality']}
Selected Expected-by-Others Adjectives: {', '.join(expected_adjectives)}

Provide:
1. A realistic PI-style profile archetype name.
2. Concise executive summary of natural command style vs. perceived shore/company expectations.
3. Factor insights for Dominance, Extraversion, Patience, and Formality.
4. Energy drain / stress risks if Self vs. Expected deltas exist.
5. Shipboard strengths for ULCV container command.
6. 4-5 authentic, non-faked interview talking points helping the Master explain their natural profile honestly to a Fleet Superintendent / HR Director."""

        response, _ = await self._call_with_retry(
            contents=prompt,
            schema_cls=PIBehavioralAnalysisOutput,
            system_instruction="You are an Executive Maritime Psychologist & Talent Advisor specializing in Predictive Index (PI) behavioral profiling for Senior Ship Masters.",
            temperature=0.35,
        )
        return parse_structured_response(response, PIBehavioralAnalysisOutput)

    async def start_superintendent_interview(
        self,
        *,
        company_profile: str,
        focus_topic: str,
        star_stories: list[dict],
        language: str = "en",
    ) -> str:
        """Generate the opening probing question from the Marine Superintendent."""
        profile = COMPANY_PROFILES.get(company_profile, COMPANY_PROFILES["Maersk-like Liner"])
        stories_ctx = ""
        if star_stories:
            summaries = "\n".join(
                f"- [{s['title']}] (Tags: {s['tags']} | Context: {s['vessel_context']}): {s['situation'][:180]}"
                for s in star_stories[:8]
            )
            stories_ctx = f"\nCandidate's documented STAR Command Stories (you may probe or challenge details from these):\n{summaries}\n"

        lang_rule = (
            "Conduct the interview in natural professional RUSSIAN (keeping standard international maritime terms like ISM, SOLAS, ECDIS, PSC, LOI, CII, STAR in English)."
            if language == "ru"
            else "Conduct the interview in crisp, authentic Maritime Business ENGLISH."
        )

        prompt = f"""You are interviewing a seasoned Container Ship Master (14 years in command) for command of a flagship container vessel.
Company Profile: {profile['label']}
Company Operational Priorities: {profile['focus']}
Interview Focus Topic: {focus_topic}
Language Requirement: {lang_rule}
{stories_ctx}

Ask ONE sharp, realistic, probing opening interview question (2-4 sentences). Do NOT greet excessively or ask multiple questions. Speak directly as the Marine Superintendent."""

        response, _ = await self._call_with_retry(
            contents=prompt,
            schema_cls=None,
            system_instruction=profile["persona"],
            temperature=0.45,
        )
        return (response.text or "").strip()

    async def evaluate_superintendent_answer(
        self,
        *,
        company_profile: str,
        focus_topic: str,
        history: list[dict[str, str]],
        user_answer: str,
        star_stories: list[dict],
        language: str = "en",
    ) -> SuperintendentEvaluationOutput:
        """Evaluate the Master's answer and produce structured coaching + 1 follow-up question."""
        profile = COMPANY_PROFILES.get(company_profile, COMPANY_PROFILES["Maersk-like Liner"])
        transcript = "\n".join(
            f"{'SUPERINTENDENT' if m['role'] == 'superintendent' else 'MASTER CANDIDATE'}: {m['content']}"
            for m in history[-8:]
        )
        stories_ctx = ""
        if star_stories:
            summaries = "\n".join(
                f"- {s['title']} ({s['tags']}): Situation={s['situation'][:120]} | Result={s['result'][:100]}"
                for s in star_stories[:6]
            )
            stories_ctx = f"\nCandidate's STAR Story Bank (reference relevant ones in coaching if helpful):\n{summaries}\n"

        lang_rule = (
            "Write ALL feedback (strengths, red_flags, polished_answer, follow_up_question) in professional RUSSIAN (keeping standard maritime acronyms SOLAS/ISM/LOI/CII/PSC in English)."
            if language == "ru"
            else "Write ALL feedback and follow-up question in crisp Maritime Business ENGLISH."
        )

        prompt = f"""Company Profile: {profile['label']} ({profile['focus']})
Focus Area: {focus_topic}
Language Requirement: {lang_rule}
{stories_ctx}
Recent Interview Transcript:
{transcript}

MASTER CANDIDATE'S LATEST ANSWER:
\"\"\"{user_answer}\"\"\"

Evaluate strictly as a Marine/Fleet Superintendent interviewing a 14-year Master Mariner.
Return structured JSON with:
- score (1-10)
- strengths (2-3 crisp points)
- red_flags (2-3 Superintendent doubts, missing legal/ISM/commercial nuances, or red flags)
- polished_answer (a natural, authoritative spoken model answer of AT MOST 150 words in first person)
- follow_up_question (ONE tough, logical follow-up probing question pushing deeper on their answer or shifting to a realistic commercial/safety dilemma such as Overriding Authority, LOI without B/L, General Average, PSC detention, CII vs safety, MLC, cyber MSC.428(98), or commercial disputes)."""

        response, _ = await self._call_with_retry(
            contents=prompt,
            schema_cls=SuperintendentEvaluationOutput,
            system_instruction=profile["persona"] + " Be rigorous, fair, and deeply knowledgeable in container shipping law, ISM, and operations.",
            temperature=0.35,
        )
        return parse_structured_response(response, SuperintendentEvaluationOutput)
