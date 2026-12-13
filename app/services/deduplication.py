"""Question text normalization and similarity-based deduplication engine."""

from __future__ import annotations

import re
from dataclasses import dataclass
from difflib import SequenceMatcher
from typing import Iterable


_LEADING_PREFIX_RE = re.compile(r"^\s*(?:q(?:uestion)?\s*\d+[\.\):\-]|\d+[\.\):\-])\s*", re.IGNORECASE)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_NON_ALNUM_RE = re.compile(r"[^a-z0-9\s]")
_WHITESPACE_RE = re.compile(r"\s+")

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "in", "on", "at", "to", "for", "of", "with", "by", "from", "as",
    "what", "which", "who", "whom", "whose", "when", "where", "why", "how",
    "this", "that", "these", "those", "it", "its", "your", "you", "under",
    "shall", "must", "should", "can", "could", "would", "will", "and", "or",
}


def normalize_text(text: str) -> str:
    """Normalize question text for deterministic deduplication comparisons."""
    if not text:
        return ""
    cleaned = _HTML_TAG_RE.sub(" ", text)
    cleaned = _LEADING_PREFIX_RE.sub("", cleaned)
    cleaned = cleaned.lower()
    cleaned = _NON_ALNUM_RE.sub(" ", cleaned)
    cleaned = _WHITESPACE_RE.sub(" ", cleaned).strip()
    return cleaned


def _significant_tokens(normalized: str) -> set[str]:
    tokens = {tok for tok in normalized.split() if tok not in STOP_WORDS and len(tok) > 1}
    return tokens if tokens else set(normalized.split())


def compute_similarity(norm_a: str, norm_b: str) -> tuple[float, float]:
    """Return (jaccard_similarity, sequence_similarity) between two normalized strings."""
    if not norm_a or not norm_b:
        return 0.0, 0.0
    if norm_a == norm_b:
        return 1.0, 1.0

    tokens_a = _significant_tokens(norm_a)
    tokens_b = _significant_tokens(norm_b)
    if not tokens_a or not tokens_b:
        jaccard = 0.0
    else:
        union_len = len(tokens_a | tokens_b)
        jaccard = len(tokens_a & tokens_b) / union_len if union_len else 0.0

    # Fast length-ratio guard before SequenceMatcher
    len_a, len_b = len(norm_a), len(norm_b)
    if min(len_a, len_b) / max(len_a, len_b) < 0.55 and jaccard < 0.55:
        seq_ratio = jaccard
    else:
        seq_ratio = SequenceMatcher(None, norm_a, norm_b).ratio()

    return jaccard, seq_ratio


@dataclass
class DeduplicationResult:
    is_duplicate: bool
    reason: str
    max_similarity: float
    normalized_text: str


def check_duplicate(
    candidate_text: str,
    existing_normalized_texts: Iterable[str],
    *,
    jaccard_threshold: float = 0.72,
    sequence_threshold: float = 0.80,
) -> DeduplicationResult:
    """Check whether a candidate question duplicates any existing normalized text."""
    norm = normalize_text(candidate_text)
    if not norm:
        return DeduplicationResult(True, "Empty question after normalization", 1.0, norm)

    max_sim = 0.0
    for existing in existing_normalized_texts:
        if norm == existing:
            return DeduplicationResult(True, "Exact normalized match", 1.0, norm)

        jaccard, seq_ratio = compute_similarity(norm, existing)
        combined_max = max(jaccard, seq_ratio)
        if combined_max > max_sim:
            max_sim = combined_max

        if jaccard >= jaccard_threshold:
            return DeduplicationResult(
                True,
                f"High token overlap (Jaccard={jaccard:.2f})",
                combined_max,
                norm,
            )
        if seq_ratio >= sequence_threshold:
            return DeduplicationResult(
                True,
                f"High string similarity (Seq={seq_ratio:.2f})",
                combined_max,
                norm,
            )

    return DeduplicationResult(False, "Unique", max_sim, norm)
