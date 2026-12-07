"""Mutation tests verifying single-field perturbations alter outputs."""

from __future__ import annotations

from pals_protege_mnemosyne_pacer.engine import (
    compute_canonical_receipt,
    evaluate_feynman_explanation,
    schedule_fsrs_review,
)


def test_mutation_dropping_required_concept_fails_feynman() -> None:
    r1 = evaluate_feynman_explanation(
        "Entropy measures disorder because states multiply.", ("entropy", "disorder")
    )
    r2 = evaluate_feynman_explanation(
        "Entropy measures something.", ("entropy", "disorder")
    )
    assert r1.passed is True
    assert r2.passed is False


def test_mutation_fsrs_rating_1_vs_4_stability_diverges() -> None:
    s1 = schedule_fsrs_review(stability=10.0, difficulty=5.0, rating=1, elapsed_days=10.0)
    s4 = schedule_fsrs_review(stability=10.0, difficulty=5.0, rating=4, elapsed_days=10.0)
    assert s1.new_stability < s4.new_stability


def test_mutation_receipt_changes_on_edit() -> None:
    assert compute_canonical_receipt({"x": 1}) != compute_canonical_receipt({"x": 2})
