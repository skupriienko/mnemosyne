"""5-Module Adaptive Learning, Feynman, Cloze, ZPD PID & FSRS Engine."""

from __future__ import annotations

import hashlib
import hmac
import json
import math
import re
from collections import deque
from typing import Any

from pals_protege_mnemosyne_pacer.models import (
    ClozeChallenge,
    CurriculumPlan,
    FeynmanReport,
    FsrsSchedule,
    PacerStep,
    SkillNode,
)

ENGINE_VERSION = "0.1.0"

_CAUSAL_MARKERS = frozenset(
    {"because", "therefore", "thus", "hence", "since", "causes", "leads to", "results in"}
)


# ---------------------------------------------------------------------------
# Module 1: PALS Personalized Skill-DAG Curriculum Synthesizer
# ---------------------------------------------------------------------------
def synthesize_curriculum(skills: tuple[SkillNode, ...]) -> CurriculumPlan:
    """Synthesize a topological learning path from a skill-DAG (detects cycles)."""
    if not skills:
        return CurriculumPlan((), (), 0, None)

    node_map: dict[str, SkillNode] = {s.skill_id: s for s in skills}
    in_degree: dict[str, int] = {s.skill_id: 0 for s in skills}
    dependents: dict[str, list[str]] = {s.skill_id: [] for s in skills}

    for s in skills:
        for pre in s.prerequisites:
            if pre not in node_map:
                raise ValueError(f"Unknown prerequisite {pre!r} for skill {s.skill_id!r}.")
            in_degree[s.skill_id] += 1
            dependents[pre].append(s.skill_id)

    queue: deque[str] = deque(sorted(sid for sid, deg in in_degree.items() if deg == 0))
    ordered: list[str] = []

    while queue:
        sid = queue.popleft()
        ordered.append(sid)
        for dep in sorted(dependents[sid]):
            in_degree[dep] -= 1
            if in_degree[dep] == 0:
                queue.append(dep)

    if len(ordered) != len(skills):
        raise ValueError("Skill dependency graph contains a cycle.")

    remaining = tuple(sid for sid in ordered if not node_map[sid].mastered)
    total_mins = sum(node_map[sid].estimated_minutes for sid in remaining)
    next_id = remaining[0] if remaining else None

    return CurriculumPlan(
        ordered_skill_ids=tuple(ordered),
        remaining_skill_ids=remaining,
        total_remaining_minutes=total_mins,
        next_recommended_id=next_id,
    )


# ---------------------------------------------------------------------------
# Module 2: YELLOW #13 Apprentice / Uchen (Feynman Completeness Evaluator)
# ---------------------------------------------------------------------------
def evaluate_feynman_explanation(
    explanation_text: str,
    required_concepts: tuple[str, ...],
) -> FeynmanReport:
    """Evaluate Protege-Effect Feynman explanation completeness and causal depth."""
    lowered = explanation_text.lower()
    covered: list[str] = []
    missing: list[str] = []
    for concept in required_concepts:
        if concept.lower() in lowered:
            covered.append(concept)
        else:
            missing.append(concept)

    causal_hits = sum(lowered.count(marker) for marker in _CAUSAL_MARKERS)
    concept_ratio = (len(covered) / len(required_concepts)) if required_concepts else 1.0
    causal_bonus = min(0.2, causal_hits * 0.05)
    score = round(min(1.0, concept_ratio * 0.8 + causal_bonus), 4)

    return FeynmanReport(
        completeness_score=score,
        covered_concepts=tuple(covered),
        missing_concepts=tuple(missing),
        causal_connector_count=causal_hits,
        passed=len(missing) == 0 and score >= 0.75,
    )


# ---------------------------------------------------------------------------
# Module 3: YELLOW #52 Echo / Testing Effect (Cloze Challenge Generator)
# ---------------------------------------------------------------------------
def generate_cloze_challenges(
    text: str,
    max_cards: int = 5,
) -> tuple[ClozeChallenge, ...]:
    """Deterministically generate active-recall cloze cards from study notes."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if len(s.strip()) > 15]
    cards: list[ClozeChallenge] = []
    for idx, sent in enumerate(sentences[:max_cards]):
        words = re.findall(r"\b[A-Za-z][A-Za-z0-9_-]{4,}\b", sent)
        if not words:
            continue
        target = max(words, key=len)
        prompt = re.sub(rf"\b{re.escape(target)}\b", "[____]", sent, count=1)
        cards.append(
            ClozeChallenge(
                card_id=f"CLOZE-{idx + 1:03d}",
                prompt=prompt,
                answer=target,
                source_sentence=sent,
            )
        )
    return tuple(cards)


# ---------------------------------------------------------------------------
# Module 4: #140 Adaptive Learning Pacer (ZPD Difficulty PID Controller)
# ---------------------------------------------------------------------------
def step_zpd_pacer(
    *,
    success_rate: float,
    current_difficulty: float,
    target_mastery: float = 0.80,
    kp: float = 0.4,
) -> PacerStep:
    """Compute next ZPD difficulty level using proportional feedback control."""
    if not (0.0 <= success_rate <= 1.0):
        raise ValueError("success_rate must be in [0.0, 1.0].")
    if not (0.0 <= current_difficulty <= 1.0):
        raise ValueError("current_difficulty must be in [0.0, 1.0].")

    error = success_rate - target_mastery
    adjustment = round(kp * error, 4)
    next_diff = round(max(0.1, min(1.0, current_difficulty + adjustment)), 4)

    if abs(error) <= 0.08:
        zone = "ZPD_OPTIMAL"
    elif error > 0.08:
        zone = "TOO_EASY_STEP_UP"
    else:
        zone = "TOO_HARD_STEP_DOWN"

    return PacerStep(
        previous_difficulty=current_difficulty,
        next_difficulty=next_diff,
        success_rate=success_rate,
        target_mastery=target_mastery,
        adjustment=adjustment,
        zone_status=zone,
    )


# ---------------------------------------------------------------------------
# Module 5: #135 Mnemosyne (FSRS Retention & Interval Scheduler)
# ---------------------------------------------------------------------------
def schedule_fsrs_review(
    *,
    stability: float,
    difficulty: float,
    rating: int,
    elapsed_days: float,
    desired_retention: float = 0.90,
) -> FsrsSchedule:
    """Compute FSRS v4-style stability, difficulty, retrievability, and next interval."""
    if stability <= 0:
        raise ValueError("stability must be > 0.")
    if not (1.0 <= difficulty <= 10.0):
        raise ValueError("difficulty must be in [1.0, 10.0].")
    if rating not in {1, 2, 3, 4}:
        raise ValueError("rating must be 1 (Again), 2 (Hard), 3 (Good), or 4 (Easy).")
    if elapsed_days < 0:
        raise ValueError("elapsed_days cannot be negative.")
    if not (0.5 <= desired_retention < 1.0):
        raise ValueError("desired_retention must be in [0.5, 1.0).")

    retrievability = round(math.exp(math.log(0.9) * (elapsed_days / stability)), 4)
    new_diff = max(1.0, min(10.0, round(difficulty - 0.5 * (rating - 3), 4)))

    if rating == 1:
        new_stab = max(0.5, round(stability * 0.4, 4))
    else:
        mult = {2: 1.2, 3: 2.0, 4: 2.8}[rating]
        factor = 1.0 + (11.0 - new_diff) * 0.1 * mult * (1.0 - retrievability + 0.2)
        new_stab = round(max(stability + 0.1, stability * factor), 4)

    raw_interval = new_stab * (math.log(desired_retention) / math.log(0.9))
    next_days = max(1, round(raw_interval))

    return FsrsSchedule(
        new_stability=new_stab,
        new_difficulty=new_diff,
        retrievability=retrievability,
        next_interval_days=next_days,
    )


def compute_canonical_receipt(payload: dict[str, Any]) -> str:
    """Compute deterministic canonical SHA-256 receipt."""
    encoded = json.dumps(
        {"engine_version": ENGINE_VERSION, "payload": payload},
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def verify_canonical_receipt(payload: dict[str, Any], expected_sha256: str) -> bool:
    """Verify canonical SHA-256 receipt."""
    return hmac.compare_digest(
        compute_canonical_receipt(payload), expected_sha256.strip().lower()
    )
