---
name: mnemosyne
description: Synthesize skill-DAG curricula, evaluate Feynman explanations, generate cloze recall challenges, pace ZPD difficulty, and schedule FSRS reviews.
---

# mnemosyne Skill

Zero-dependency 5-module adaptive learning & knowledge retention suite.

## Commands

- `mnemosyne curriculum <skills.json>` — Synthesize topological skill-DAG learning path.
- `mnemosyne feynman <eval.json>` — Score Feynman explanation completeness.
- `mnemosyne cloze <notes.txt>` — Generate active-recall cloze challenges.
- `mnemosyne pacer --success-rate 0.85 --current-diff 0.5` — Compute ZPD PID difficulty step.
- `mnemosyne fsrs --stability 5.0 --difficulty 4.0 --rating 3 --elapsed-days 4` — Compute FSRS next interval.
- `mnemosyne-mcp` — Run MCP 2026-07-28 stdio JSON-RPC 2.0 server (4 MiB guard).

## MCP Tools

- `synthesize_skill_curriculum`
- `evaluate_feynman_explanation`
- `generate_cloze_challenges`
- `step_zpd_pacer`
- `schedule_fsrs_review`
