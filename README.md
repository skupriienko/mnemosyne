# mnemosyne

> Self-directed technical learning stalls when prerequisites are skipped, explanations hide gaps, and review intervals ignore forgetting curves. `mnemosyne` sequences skill-DAG curricula, scores Feynman explanations, generates cloze recall cards, tunes difficulty via a ZPD PID pacer, and schedules FSRS spaced-repetition intervals.


![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/mnemosyne/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/mnemosyne/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)

## The Problem
Self-directed technical learning stalls when prerequisites are skipped, explanations hide gaps, and review intervals ignore forgetting curves. `mnemosyne` sequences skill-DAG curricula, scores Feynman explanations, generates cloze recall cards, tunes difficulty via a ZPD PID pacer, and schedules FSRS spaced-repetition intervals.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Overview of this section for `mnemosyne`.

### Python API (`examples/quickstart.py`)

```python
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
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
mnemosyne --help
```

Available subcommands: `curriculum`, `feynman`, `cloze`, `pacer`, `fsrs`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "mnemosyne": {
      "command": "mnemosyne-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `synthesize_curriculum`, `evaluate_feynman_explanation`, `generate_cloze_challenges`, `step_zpd_pacer`, `schedule_fsrs_review`.
- `models.py` — `SkillNode`, `CurriculumPlan`, `FeynmanReport`, `ClozeChallenge`, `PacerStep`, `FsrsSchedule`.

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Dimension | Static Flashcard Apps | Heavy LMS Platforms | `mnemosyne` |
| :--- | :--- | :--- | :--- |
| Skill-DAG Curriculum Sequencing | No | Partial | Yes (`synthesize_curriculum`) |
| Feynman + Cloze + ZPD PID + FSRS | FSRS only | No | Unified zero-dep engine |
| Stdio MCP Server | No | No | Yes (`mnemosyne-mcp`) |

## When NOT to Use

Do not use `mnemosyne` as a full LMS gradebook or multi-tenant classroom video platform.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
