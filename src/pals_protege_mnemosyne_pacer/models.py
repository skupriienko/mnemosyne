"""Typed domain models for the 5-Module Adaptive Learning & Retention Suite."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class SkillNode:
    """Single node in a PALS skill-DAG."""

    skill_id: str
    title: str
    prerequisites: tuple[str, ...] = ()
    mastered: bool = False
    estimated_minutes: int = 30


@dataclass(frozen=True, slots=True)
class CurriculumPlan:
    """Synthesized PALS topological learning path."""

    ordered_skill_ids: tuple[str, ...]
    remaining_skill_ids: tuple[str, ...]
    total_remaining_minutes: int
    next_recommended_id: str | None

    def to_dict(self) -> dict[str, Any]:
        """Serialize plan to a JSON-compatible dictionary."""
        return {
            "ordered_skill_ids": list(self.ordered_skill_ids),
            "remaining_skill_ids": list(self.remaining_skill_ids),
            "total_remaining_minutes": self.total_remaining_minutes,
            "next_recommended_id": self.next_recommended_id,
        }


@dataclass(frozen=True, slots=True)
class FeynmanReport:
    """Protege-Effect (#13) Feynman explanation completeness evaluation."""

    completeness_score: float
    covered_concepts: tuple[str, ...]
    missing_concepts: tuple[str, ...]
    causal_connector_count: int
    passed: bool

    def to_dict(self) -> dict[str, Any]:
        """Serialize report to a JSON-compatible dictionary."""
        return {
            "completeness_score": self.completeness_score,
            "covered_concepts": list(self.covered_concepts),
            "missing_concepts": list(self.missing_concepts),
            "causal_connector_count": self.causal_connector_count,
            "passed": self.passed,
        }


@dataclass(frozen=True, slots=True)
class ClozeChallenge:
    """Single Echo (#52) active-recall cloze deletion card."""

    card_id: str
    prompt: str
    answer: str
    source_sentence: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize cloze card to a JSON-compatible dictionary."""
        return {
            "card_id": self.card_id,
            "prompt": self.prompt,
            "answer": self.answer,
            "source_sentence": self.source_sentence,
        }


@dataclass(frozen=True, slots=True)
class PacerStep:
    """Adaptive Learning Pacer (#140) ZPD difficulty PID output."""

    previous_difficulty: float
    next_difficulty: float
    success_rate: float
    target_mastery: float
    adjustment: float
    zone_status: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize pacer step to a JSON-compatible dictionary."""
        return {
            "previous_difficulty": self.previous_difficulty,
            "next_difficulty": self.next_difficulty,
            "success_rate": self.success_rate,
            "target_mastery": self.target_mastery,
            "adjustment": self.adjustment,
            "zone_status": self.zone_status,
        }


@dataclass(frozen=True, slots=True)
class FsrsSchedule:
    """Mnemosyne (#135) FSRS spaced-repetition schedule output."""

    new_stability: float
    new_difficulty: float
    retrievability: float
    next_interval_days: int

    def to_dict(self) -> dict[str, Any]:
        """Serialize FSRS schedule to a JSON-compatible dictionary."""
        return {
            "new_stability": self.new_stability,
            "new_difficulty": self.new_difficulty,
            "retrievability": self.retrievability,
            "next_interval_days": self.next_interval_days,
        }
