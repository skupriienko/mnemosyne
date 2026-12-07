---
name: pals-protege-mnemosyne-pacer
description: Synthesize skill-DAG curricula, evaluate Feynman explanations, generate cloze recall challenges, pace ZPD difficulty, and schedule FSRS reviews.
---

# pals-protege-mnemosyne-pacer Skill

Zero-dependency 5-module adaptive learning & knowledge retention suite.

## Commands

- `pals-protege-mnemosyne-pacer curriculum <skills.json>` — Synthesize topological skill-DAG learning path.
- `pals-protege-mnemosyne-pacer feynman <eval.json>` — Score Feynman explanation completeness.
- `pals-protege-mnemosyne-pacer cloze <notes.txt>` — Generate active-recall cloze challenges.
- `pals-protege-mnemosyne-pacer pacer --success-rate 0.85 --current-diff 0.5` — Compute ZPD PID difficulty step.
- `pals-protege-mnemosyne-pacer fsrs --stability 5.0 --difficulty 4.0 --rating 3 --elapsed-days 4` — Compute FSRS next interval.
- `pals-protege-mnemosyne-pacer-mcp` — Run MCP 2026-07-28 stdio JSON-RPC 2.0 server (4 MiB guard).

## MCP Tools

- `synthesize_skill_curriculum`
- `evaluate_feynman_explanation`
- `generate_cloze_challenges`
- `step_zpd_pacer`
- `schedule_fsrs_review`
