# Architecture — `mnemosyne`

**`mnemosyne`** (`v0.1.2`, `Apache-2.0`, `requires-python = ">=3.11"`, `dependencies = []`) replaces ad-hoc study plans with **deterministic skill-DAG curricula**, **Feynman explanation completeness checks**, **cloze recall generation**, **ZPD PID difficulty pacing**, and **FSRS spaced-repetition scheduling**—exposed via CLI (`mnemosyne`) and Stdio MCP server (`mnemosyne-mcp`).

## Dual-Plane System Topology

```text
+------------------------------------------------------------------------------+
|                       Client & Agent Entrypoints                             |
|   CLI: mnemosyne (mnemosyne.cli:main)  |  MCP: mnemosyne-mcp                 |
+--------------------------------------+---------------------------------------+
                                       |
                                       v
+------------------------------------------------------------------------------+
|                  Python Learning Plane (src/mnemosyne/)                      |
|   Skill-DAG Curriculum     — topological ordering over prerequisite graph    |
|   Feynman Completeness     — detects gaps in learner explanations            |
|   Cloze Recall Generator   — converts key concepts into active-recall items  |
|   ZPD PID Pacer            — smooth proportional-integral-derivative pacing  |
|   FSRS Scheduler           — DSR (Difficulty, Stability, Retrievability)     |
+--------------------+----------------------------------+----------------------+
                     |                                  |
                     v                                  v
+------------------------------------+  +--------------------------------------+
|   Zero-Dependency Stdlib Engine    |  |   Deterministic Study Schedule       |
|   requires-python = ">=3.11"       |  |   Optimal next-skill & review queue  |
|   `py.typed` exported              |  |   No cloud sync or LLM API required  |
+--------------------+---------------+  +------------------+-------------------+
                     |                                     |
                     +------------------+------------------+
                                        v
+------------------------------------------------------------------------------+
|                Adaptive Study Plan & Review Receipt (CLI / MCP)              |
|   Bridges macro curriculum DAG ordering with micro FSRS memory scheduling    |
+------------------------------------------------------------------------------+
```

## Core Learning Planes

### 1. Deterministic Skill-DAG Curriculum
- Orders concepts topologically from prerequisite edges so learners never jump to dependent skills before mastering foundations.

### 2. Feynman Explanation Completeness Checks
- Evaluates learner-written explanations for missing causal links, undefined jargon, and structural gaps—operationalizing the Feynman technique deterministically without LLM calls.

### 3. Cloze Recall Generation
- Extracts atomic concept statements into fill-in-the-blank cloze prompts for active retrieval practice.

### 4. ZPD PID Difficulty Pacing
- Applies a proportional-integral-derivative (`PID`) controller over recent performance to keep task difficulty smoothly inside Vygotsky's Zone of Proximal Development (`ZPD`), avoiding oscillation between boredom and overload.

### 5. FSRS Spaced-Repetition Scheduling
- Schedules micro-level memory reviews using the DSR (`Difficulty`, `Stability`, `Retrievability`) forgetting-curve framework so items resurface right before recall drops below target retention.

## Key Source Modules & Symbols

| Module / Path | Primary Responsibility | Key Symbols / Contracts |
| :--- | :--- | :--- |
| `src/mnemosyne/` | Skill-DAG, Feynman, cloze, ZPD PID & FSRS | `mutmut` target package |
| `src/mnemosyne/cli.py` | CLI entrypoint | `mnemosyne.cli:main` (`mnemosyne`) |
| `src/mnemosyne/mcp_server.py` | Stdio MCP server entrypoint | `mnemosyne.mcp_server:main` (`mnemosyne-mcp`) |
| `src/mnemosyne/py.typed` | PEP 561 strict typing marker | `mypy --strict` (`python_version = "3.11"`) |
| `tests/` | Unit & curriculum test suites | `pytest -ra` |

## AIAG-VDA FMEA Failure Mode Matrix

| Failure Mode | Potential Effect | Severity | Occurrence | Detection | Mitigation |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Cycle in prerequisite skill DAG | Undefined study order | High | Low | High | Deterministic cycle detection / topological gate |
| "Ease Hell" trapped review intervals | Excessive daily review load | Medium | High | High | FSRS DSR scheduling instead of SM-2 ease floor |
| PID difficulty oscillation | Boredom/overload swings | Medium | Medium | Medium | Tuned ZPD PID damping |
| Shallow Feynman explanation passed | Illusion of mastery | Medium | Medium | Medium | Completeness check for missing causal concepts |
| Non-deterministic cloze extraction | Flaky regression tests | Low | Low | High | Deterministic stdlib text processing |
| Missing personal revlog fitting | Suboptimal FSRS defaults | Low | Medium | Low | Pair with `py-fsrs` / `fsrs-rs` optimizer for large decks |
| Misuse as GUI flashcard app | Missing mobile/desktop sync | Low | Low | High | Pair with `Anki` or `Obsidian` for UI |
| Warning regressions in tests | Silent deprecation break | Low | Low | High | `pytest -ra` + `ruff` + `mypy --strict` |

## Verification & Quality Gates

- **Tests:** `pytest` (`testpaths = ["tests"]`, `addopts = "-ra"`).
- **Static Checks:** `ruff` (`target-version = "py311"`, `line-length = 100`, `select = ["E", "F", "I", "UP", "B", "SIM", "RUF"]`), `mypy` (`strict = true`, `python_version = "3.11"`).
- **Mutation Testing:** `mutmut` targeting `src/mnemosyne` (`tests_dir = ["tests"]`).
- **License Files:** `LICENSE`, `LICENSE-COMMERCIAL.md`, `NOTICE` (`Apache-2.0`).

## Operational & Scope Boundaries

- `mnemosyne` is a **headless, zero-dependency adaptive learning kernel** combining skill-DAG sequencing, Feynman checks, cloze generation, ZPD PID pacing, and FSRS scheduling.
- It does **not** ship a desktop/mobile flashcard GUI or cloud sync (pair with `Anki` / `Obsidian`).

## Appendix: Package Metadata

- **Version:** `0.1.2` (`Development Status :: 4 - Beta`).
- **Python Support:** `3.11`, `3.12`, `3.13` (`dependencies = []`).
- **CLI Entrypoint:** `mnemosyne = "mnemosyne.cli:main"`.
- **MCP Entrypoint:** `mnemosyne-mcp = "mnemosyne.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/mnemosyne`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/mnemosyne/issues`.
- **Keywords:** `adaptive-learning`, `skill-dag`, `feynman-technique`, `cloze-recall`, `zpd`, `fsrs`, `spaced-repetition`, `edtech`, `mcp`.
- **Build Backend:** `setuptools>=84.2.1`.
- **Typing Marker:** `mnemosyne = ["py.typed"]`.
- **Ruff Rules:** `E`, `F`, `I`, `UP`, `B`, `SIM`, `RUF`.
- **Mutation Target:** `src/mnemosyne`.
- **Zero Egress:** All study plans and schedules computed locally.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with `docs/COMPETITIVE_RESEARCH.md`.
- **Review Cadence:** Re-evaluate `py-fsrs` / `fsrs-rs` and Anki FSRS updates periodically.
- **License Note:** `Apache-2.0` with `LICENSE-COMMERCIAL.md` and `NOTICE`.
- **Next Milestone:** Add optional `Anki` `.apkg` / JSON export interoperability.
