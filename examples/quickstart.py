"""Quickstart example for mnemosyne."""

from mnemosyne import (
    SkillNode,
    evaluate_feynman_explanation,
    generate_cloze_challenges,
    schedule_fsrs_review,
    step_zpd_pacer,
    synthesize_curriculum,
)


def main() -> None:
    plan = synthesize_curriculum(
        (
            SkillNode(skill_id="s1", title="Basics", mastered=True, estimated_minutes=20),
            SkillNode(
                skill_id="s2",
                title="Graphs",
                prerequisites=("s1",),
                mastered=False,
                estimated_minutes=30,
            ),
        )
    )
    assert plan.next_recommended_id == "s2"

    feynman = evaluate_feynman_explanation(
        "Because graphs model edges between nodes, shortest paths become computable.",
        required_concepts=("graphs", "edges", "nodes"),
    )
    assert feynman.passed is True

    cards = generate_cloze_challenges(
        "Spaced repetition strengthens long-term memory recall.", max_cards=2
    )
    assert len(cards) >= 1

    pacer = step_zpd_pacer(success_rate=0.85, current_difficulty=0.5)
    fsrs = schedule_fsrs_review(stability=3.0, difficulty=5.0, rating=3, elapsed_days=2.0)
    assert fsrs.next_interval_days >= 1 and pacer.zone_status
    print("mnemosyne quickstart passed:", plan.next_recommended_id, fsrs.next_interval_days)


if __name__ == "__main__":
    main()
