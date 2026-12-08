# mnemosyne Technical Specification

**Package:** `mnemosyne` (`mnemosyne`) · **Version:** `0.1.1`

## Problem Statement

Self-directed learning stalls when prerequisites are skipped, explanations are superficial, or review intervals ignore memory decay.

## Architecture & Modules

- `engine.py` — `synthesize_curriculum`, `evaluate_feynman_explanation`, `generate_cloze_challenges`, `step_zpd_pacer`, `schedule_fsrs_review`.
- `models.py` — `SkillNode`, `CurriculumPlan`, `FeynmanReport`, `ClozeChallenge`, `PacerStep`, `FsrsSchedule`.

## Invariants & Verification

- Curriculum synthesizer respects prerequisite DAG topological order.
- FSRS scheduler always returns `next_interval_days >= 1`.
