"""Property-based tests for ZPD pacer bounds, FSRS retrievability, and DAG invariants."""

from __future__ import annotations

import random

from pals_protege_mnemosyne_pacer.engine import (
    schedule_fsrs_review,
    step_zpd_pacer,
    synthesize_curriculum,
)
from pals_protege_mnemosyne_pacer.models import SkillNode


def test_property_zpd_pacer_always_clamped() -> None:
    rng = random.Random(11)
    for _ in range(40):
        step = step_zpd_pacer(
            success_rate=rng.uniform(0.0, 1.0),
            current_difficulty=rng.uniform(0.0, 1.0),
        )
        assert 0.1 <= step.next_difficulty <= 1.0


def test_property_fsrs_retrievability_bounded() -> None:
    rng = random.Random(22)
    for _ in range(40):
        sched = schedule_fsrs_review(
            stability=rng.uniform(1.0, 30.0),
            difficulty=rng.uniform(1.0, 10.0),
            rating=rng.randint(1, 4),
            elapsed_days=rng.uniform(0.0, 30.0),
        )
        assert 0.0 < sched.retrievability <= 1.0
        assert sched.next_interval_days >= 1


def test_property_dag_prerequisites_always_precede_dependents() -> None:
    skills = tuple(
        SkillNode(f"S{i}", f"Skill {i}", (f"S{i-1}",) if i > 0 else ()) for i in range(10)
    )
    plan = synthesize_curriculum(skills)
    pos = {sid: idx for idx, sid in enumerate(plan.ordered_skill_ids)}
    for s in skills:
        for pre in s.prerequisites:
            assert pos[pre] < pos[s.skill_id]
