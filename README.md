# PALS Protégé Mnemosyne Pacer

5-module adaptive learning & retention suite: Skill-DAG curriculum, Feynman evaluator, Cloze generator, ZPD PID pacer, and FSRS scheduler.

[![CI](https://github.com/skupriienko/pals-protege-mnemosyne-pacer/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/pals-protege-mnemosyne-pacer/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

Self-directed technical learning fails when prerequisites are skipped, explanations remain shallow, or review intervals ignore memory decay. `pals-protege-mnemosyne-pacer` unifies topological skill-DAG curriculum synthesis, Feynman concept-coverage evaluation, automated cloze card generation, Zone of Proximal Development (ZPD) PID difficulty pacing, and FSRS scheduling.

| Module | Responsibility |
| :--- | :--- |
| `engine.py` | 5-module adaptive learning engine (PALS DAG, Protégé Feynman, Echo Cloze, ZPD PID, Mnemosyne FSRS) |
| `models.py` | Typed domain models (`SkillNode`, `CurriculumPlan`, `FeynmanReport`, `ClozeChallenge`, `PacerStep`, `FsrsSchedule`) |
| `cli.py` | CLI with `curriculum`, `feynman`, `cloze`, `pacer`, and `fsrs` subcommands |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) with 5 learning tools |
| `license_guard.py` | Zero-dependency commercial license guard |

## Installation

```bash
pip install "git+https://github.com/skupriienko/pals-protege-mnemosyne-pacer.git"
```

## CLI Quickstart

```bash
python -m pals_protege_mnemosyne_pacer.cli curriculum skills.json
python -m pals_protege_mnemosyne_pacer.cli feynman explanation.json
python -m pals_protege_mnemosyne_pacer.cli cloze notes.txt --max-cards 5
python -m pals_protege_mnemosyne_pacer.cli pacer --success-rate 0.72 --current-diff 0.50
```

## Python API Quickstart

```python
from pals_protege_mnemosyne_pacer import (
    evaluate_feynman_explanation,
    SkillNode,
)

report = evaluate_feynman_explanation(
    explanation="Entropy measures average surprise across outcomes.",
    required_concepts=["entropy", "surprise", "probability"],
)
```

## MCP Server Configuration

`pals-protege-mnemosyne-pacer` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `synthesize_skill_curriculum`, `evaluate_feynman_explanation`, `generate_cloze_challenges`, `step_zpd_pacer`, `schedule_fsrs_review`.

```json
{
  "mcpServers": {
    "pals-protege-mnemosyne-pacer": {
      "command": "pals-protege-mnemosyne-pacer-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0** (see [LICENSE](LICENSE)).

- **Community Seed Tier:** Free for individuals, open-source projects, and organizations with `<200 employees` and `<$10M` annual revenue.
- **Commercial & Enterprise SLA:** Organizations exceeding those thresholds or requiring priority support, custom integrations, or compliance SLAs should review [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md).
