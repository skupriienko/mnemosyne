"""Unit tests for the 5-Module Adaptive Learning & FSRS Retention Suite."""

from __future__ import annotations

from pathlib import Path

import pytest

from pals_protege_mnemosyne_pacer.engine import (
    evaluate_feynman_explanation,
    generate_cloze_challenges,
    schedule_fsrs_review,
    step_zpd_pacer,
    synthesize_curriculum,
)
from pals_protege_mnemosyne_pacer.license_guard import LicenseError, check_license, require_license
from pals_protege_mnemosyne_pacer.models import SkillNode


def test_pals_curriculum_topological_sort_and_cycle() -> None:
    skills = (
        SkillNode("S3", "Async", ("S2",), False, 45),
        SkillNode("S1", "Syntax", (), True, 30),
        SkillNode("S2", "Functions", ("S1",), False, 20),
    )
    plan = synthesize_curriculum(skills)
    assert plan.ordered_skill_ids == ("S1", "S2", "S3")
    assert plan.remaining_skill_ids == ("S2", "S3")
    assert plan.total_remaining_minutes == 65
    assert plan.next_recommended_id == "S2"

    cyclic = (
        SkillNode("A", "A", ("B",)),
        SkillNode("B", "B", ("A",)),
    )
    with pytest.raises(ValueError, match="cycle"):
        synthesize_curriculum(cyclic)


def test_feynman_and_cloze_evaluators() -> None:
    rep = evaluate_feynman_explanation(
        "Backpropagation updates weights because gradients propagate backward, "
        "therefore loss decreases.",
        ("backpropagation", "gradients", "loss"),
    )
    assert rep.passed is True
    assert rep.causal_connector_count >= 2

    cards = generate_cloze_challenges(
        "Topological sorting orders vertices in a directed acyclic graph."
    )
    assert len(cards) == 1
    assert "[____]" in cards[0].prompt


def test_zpd_pacer_and_fsrs_scheduler() -> None:
    step = step_zpd_pacer(success_rate=0.95, current_difficulty=0.5)
    assert step.next_difficulty > 0.5
    assert step.zone_status == "TOO_EASY_STEP_UP"

    sched_good = schedule_fsrs_review(stability=5.0, difficulty=4.0, rating=3, elapsed_days=5.0)
    assert sched_good.new_stability > 5.0
    assert sched_good.next_interval_days >= 1

    sched_again = schedule_fsrs_review(stability=5.0, difficulty=4.0, rating=1, elapsed_days=5.0)
    assert sched_again.new_stability < 5.0


def test_license_guard_community_and_enforced(tmp_path: Path) -> None:
    assert check_license(enforce=False).authorized is True
    missing = tmp_path / "missing"
    assert check_license(enforce=True, license_key="bad", key_path=missing).authorized is False
    with pytest.raises(LicenseError):
        require_license(enforce=True, license_key="bad", key_path=missing)

    key_file = tmp_path / "license.key"
    key_file.write_text("pals_pacer_live_token_123456", encoding="utf-8")
    status = require_license(enforce=True, key_path=key_file)
    assert status.authorized is True
    assert status.tier == "enterprise"
