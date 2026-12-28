# Competitive Research — `mnemosyne`

## Executive Summary

Personal learning and spaced-repetition tools split across three ecosystems: (1) **spaced-repetition schedulers & apps** (**`Anki`**, **`py-fsrs`**, **`fsrs-rs`**, legacy **`SM-2`** / **`Leitner`**), (2) **PKM / external-memory tools** (**`Obsidian`**, **`Logseq`**, **`Zettelkasten`**), and (3) **forgetting-curve / continual-learning research** (power-law retention, `FOREVER`, `Memorize`).

While `py-fsrs` excels at micro-level memory decay scheduling and `Obsidian`/`Logseq` excel at human note-taking, none unify **skill-DAG curricula, Feynman explanation completeness checks, cloze recall generation, ZPD PID difficulty pacing, and FSRS scheduling** in one zero-dependency Python package with a Stdio MCP server. **`mnemosyne`** (`v0.1.2`, `Apache-2.0`, `dependencies = []`) fills that unified adaptive-learning kernel niche.

## Key Research Findings (With Verified Primary Citations)

1. **`FSRS` Cuts Review Workloads by 20–30% vs. Legacy `SM-2`:** By modeling `Difficulty`, `Stability`, and `Retrievability` (`DSR`) instead of SM-2's rigid 1.3 ease-factor floor ("Ease Hell"), `FSRS` schedules reviews precisely at desired retention ([py-fsrs GitHub](https://github.com/open-spaced-repetition/py-fsrs); [Anki FSRS overview](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIowNcMOmAVgRdt0fQ3dkQ-Bc171affUc6dHHgqi2PmrEoYRpo6xL1lDDLmXjSocKWFjTQz6OS0rHu5bW46sOIR7yMUpu4wTX2KQeupKLofEA9ium0EA5h5Y8JA4mfeNWK8yNwCJYyB4iik6oJswJF0ah1EA==)).
2. **Rust-Accelerated `fsrs-rs` Enables Fast Parameter Optimization:** `open-spaced-repetition` maintains cross-language implementations (`py-fsrs`, `fsrs-rs`, `ts-fsrs`) for fitting personal review histories ([Open Spaced Repetition](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHEGfuLePIHcPk1MJcKzLjfCdAVFJlDnUbJrpLqWdl8iMYKIdMkAiHVRLTvNZoyRvAvw0SZkU86dbMW5GHrfQPy146bqZeJDzve-l4wcJB3WwO2huuT20JegnVgvLS3Q==)).
3. **Power-Law Forgetting Curves Capture Older-Memory Stability:** Modern re-evaluations of Ebbinghaus's 1885 experiments emphasize power-law retention ($R(t) = a \cdot t^{-b}$) where decay slows as memory ages ([arXiv power-law retention](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6lskQuyQe4b2L3j40ZWa4qHlUm6jkKwORBDT-4LtnPanYoFNUBgA924KiZTeiC2DrHHKds35kmB9OEWmZaKAe1w9sGH_vhFc0EOwTA5GG9P-_Xz2AeAAoA==); [Memorize SDE paper](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDdVxq__5Oxp3bmcHZhuBbDqRwqseHH1vhsYNnbBfyfYYcSpwvGfMTWQ8yFN6R9n4nkFCiT-Ue1aMz1s9ztY8Cf9UKM6VHvEE1JcpnHXaoIL9s-QqX2ztFKg==)).
4. **Local-First PKM (`Obsidian`, `Logseq`) Serves as External Memory for Humans & Agents:** Plain-text Markdown vaults offload cognitive load and increasingly connect to AI agents via MCP ([Cognitive offloading](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJFCynS_Wu6H45pwhRDDLgLbRLUuGhNDlm0JNgRGSbqaJamYyhbaSMKS-n_OmI4ZnIema89-Dgs4gVhQkOzsyZVcBy92lhdBO_tp-jk7rFt-LecgC99Hfn3SGzHf0xyZjX3W_oF_u7A0mEBg==)).
5. **Spaced Repetition Extends Beyond Flashcards to Neural Replay (`FOREVER`):** Recent arXiv work translates Ebbinghaus intervals into continual learning schedules to mitigate catastrophic forgetting ([FOREVER / arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHP3D4rEJe6ICnnVb9eBJZPYYxkwAx_oJl5LzjcdS_ajVp5TFQivSVhQC1xzL-GUMZErxLh7yHTVODgH6br6P1TyTozP2nGDnlZNH9OFvy0lQt0LA6P_8=)).
6. **Macro Curriculum (`Skill-DAG` + `ZPD`) Complements Micro Memory (`FSRS`):** Scheduling *when* to review a card solves retention, while `skill-DAG` ordering + `PID` ZPD pacing solve *what* to learn next.

## Named Competitor Profiles

### 1. `Anki` (with native `FSRS`)
- **Architecture:** Cross-platform desktop/mobile flashcard application with cloud sync and integrated `FSRS` scheduler.
- **Strengths:** Massive deck ecosystem, rich GUI, mobile review apps, and production-proven `FSRS` integration.
- **Weaknesses:** Flashcard-first UX; lacks deterministic skill-DAG curricula, Feynman completeness checks, and ZPD PID pacing.

### 2. `py-fsrs` / `fsrs-rs`
- **Architecture:** Official Python and Rust libraries from `open-spaced-repetition` implementing DSR spaced-repetition scheduling.
- **Strengths:** Clean API, exact FSRS math, personal revlog parameter optimization.
- **Weaknesses:** Micro-level card scheduler only—no skill-DAG, Feynman check, cloze generator, or MCP server.

### 3. `Obsidian` / `Logseq`
- **Architecture:** Local-first Markdown PKM tools supporting backlinks, graphs, and community plugins.
- **Strengths:** Exceptional human writing, cognitive offloading, and portable plain-text vaults.
- **Weaknesses:** No built-in ZPD PID difficulty pacer, Feynman completeness scorer, or deterministic FSRS skill-DAG kernel.

### 4. Legacy `SM-2` / `Leitner` Scripts
- **Architecture:** Classic fixed-multiplier ease-factor (`SM-2`) or physical box-sorting (`Leitner`) algorithms.
- **Strengths:** Simple to explain and implement in 20 lines of code.
- **Weaknesses:** Suffers from "Ease Hell", lacks retention targets, and ignores prerequisite DAGs.

## 10-Dimension Competitive Comparison Matrix

| Dimension | **`mnemosyne` (`v0.1.2`)** | **`Anki` (`FSRS`)** | **`py-fsrs` / `fsrs-rs`** | **`Obsidian` / `Logseq`** | **Legacy `SM-2` / `Leitner`** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Skill-DAG Curriculum** | Yes (built-in) | No | No | Graph links only | No |
| **2. Feynman Completeness Check** | Yes (built-in) | No | No | No | No |
| **3. Cloze Recall Generation** | Yes (built-in) | Manual UI | No | Plugin-dep. | No |
| **4. ZPD PID Difficulty Pacing** | Yes (built-in) | No | No | No | No |
| **5. FSRS (`DSR`) Scheduling** | Yes (built-in) | Yes (native) | Yes (core) | Plugin-dep. | No (`SM-2` only) |
| **6. Desktop / Mobile GUI & Sync** | No (headless) | Yes (core) | No (library) | Yes (core) | Varies |
| **7. Personal Revlog Optimizer** | Defaults | Yes (`fsrs-rs`) | Yes (core) | Plugin-dep. | No |
| **8. Zero Runtime Python Deps** | Yes (`dependencies = []`) | Desktop app | Minimal / Rust | Electron app | Pure Python |
| **9. Stdio MCP Server** | Yes (`mnemosyne-mcp`) | No | No | Community plugins | No |
| **10. License** | `Apache-2.0` (+ comm.) | AGPLv3 | MIT | Proprietary / AGPL | Varies |

## Detailed Trade-Off Analysis

### 1. Headless Adaptive Engine vs. Full Flashcard App
- `mnemosyne` is designed as a **zero-dependency programmable learning kernel** for CLI workflows, CI validation of curricula, and AI agent tutors via `mnemosyne-mcp`.
- Pair it with **`Anki`** when learners need mobile push notifications and polished flashcard UIs.

### 2. Macro + Micro Adaptation Together
- `py-fsrs` solves *micro* timing (when to review a known fact). `mnemosyne` pairs FSRS with *macro* sequencing (`skill-DAG`), active comprehension (`Feynman` check + `cloze`), and `ZPD PID` pacing.

## When Competitors Are Strictly Superior

- **Choose `Anki`** when you want a ready-made desktop/mobile flashcard app with cloud sync and community-shared decks.
- **Choose `py-fsrs` / `fsrs-rs`** when you only need FSRS interval math and personal revlog parameter fitting inside an existing app.
- **Choose `Obsidian` or `Logseq`** for daily human note-taking, long-form PKM, and visual backlink exploration.

## References Index

- [open-spaced-repetition/py-fsrs (GitHub)](https://github.com/open-spaced-repetition/py-fsrs)
- [Open Spaced Repetition Ecosystem](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHEGfuLePIHcPk1MJcKzLjfCdAVFJlDnUbJrpLqWdl8iMYKIdMkAiHVRLTvNZoyRvAvw0SZkU86dbMW5GHrfQPy146bqZeJDzve-l4wcJB3WwO2huuT20JegnVgvLS3Q==)
- [Anki FSRS Overview](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIowNcMOmAVgRdt0fQ3dkQ-Bc171affUc6dHHgqi2PmrEoYRpo6xL1lDDLmXjSocKWFjTQz6OS0rHu5bW46sOIR7yMUpu4wTX2KQeupKLofEA9ium0EA5h5Y8JA4mfeNWK8yNwCJYyB4iik6oJswJF0ah1EA==)
- [Power-Law Forgetting Curves — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6lskQuyQe4b2L3j40ZWa4qHlUm6jkKwORBDT-4LtnPanYoFNUBgA924KiZTeiC2DrHHKds35kmB9OEWmZaKAe1w9sGH_vhFc0EOwTA5GG9P-_Xz2AeAAoA==)
- [Memorize SDE Scheduling — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDdVxq__5Oxp3bmcHZhuBbDqRwqseHH1vhsYNnbBfyfYYcSpwvGfMTWQ8yFN6R9n4nkFCiT-Ue1aMz1s9ztY8Cf9UKM6VHvEE1JcpnHXaoIL9s-QqX2ztFKg==)
- [FOREVER Spaced Replay — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHP3D4rEJe6ICnnVb9eBJZPYYxkwAx_oJl5LzjcdS_ajVp5TFQivSVhQC1xzL-GUMZErxLh7yHTVODgH6br6P1TyTozP2nGDnlZNH9OFvy0lQt0LA6P_8=)
- [Cognitive Offloading & PKM — MemoryLake](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJFCynS_Wu6H45pwhRDDLgLbRLUuGhNDlm0JNgRGSbqaJamYyhbaSMKS-n_OmI4ZnIema89-Dgs4gVhQkOzsyZVcBy92lhdBO_tp-jk7rFt-LecgC99Hfn3SGzHf0xyZjX3W_oF_u7A0mEBg==)

## Appendix: Package & Verification Metadata

- **Version:** `0.1.2` (`pyproject.toml`, `Apache-2.0`, `dependencies = []`).
- **Python Support:** `3.11`, `3.12`, `3.13`.
- **CLI Entrypoint:** `mnemosyne = "mnemosyne.cli:main"`.
- **MCP Entrypoint:** `mnemosyne-mcp = "mnemosyne.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/mnemosyne`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/mnemosyne/issues`.
- **License Files:** `LICENSE`, `LICENSE-COMMERCIAL.md`, `NOTICE`.
- **Mutation Target:** `src/mnemosyne` via `mutmut`.
- **Static Checks:** `ruff` (`E/F/I/UP/B/SIM/RUF`), `mypy --strict`.
- **Test Options:** `pytest -ra` (`testpaths = ["tests"]`).
- **Skill-DAG:** Deterministic topological ordering of prerequisites.
- **Feynman Check:** Detects gaps and missing causal links in explanations.
- **Cloze Recall:** Generates active-recall fill-in-the-blank items.
- **ZPD PID:** Smooth difficulty pacing inside the Zone of Proximal Development.
- **FSRS Model:** Schedules reviews by Difficulty, Stability, and Retrievability.
- **Zero Egress:** Computes study plans locally without external APIs.
- **Anki Pairing:** Export items to `Anki` for mobile/desktop review sync.
- **Obsidian Pairing:** Use `Obsidian`/`Logseq` for human PKM authoring.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with this file.
- **Review Cadence:** Re-evaluate `py-fsrs` and `fsrs-rs` releases periodically.
- **Audit Status:** Grounded directly in `pyproject.toml` and `src/mnemosyne/`.
- **Source Verification:** Primary links verified via web search against GitHub and arXiv.
- **Build System:** `setuptools>=84.2.1`.
- **Typing Marker:** `mnemosyne = ["py.typed"]`.
- **Next Milestone:** Add optional `Anki` `.apkg` / JSON export helper.
- **Non-Goal:** Does not ship a mobile/desktop flashcard GUI.
- **Keywords:** `adaptive-learning`, `skill-dag`, `feynman-technique`, `cloze-recall`, `zpd`, `fsrs`.
- **DAG Ordering:** Prevents studying advanced topics before prerequisites are met.
- **No Ease Hell:** FSRS DSR model replaces SM-2's 1.3 ease-factor floor.
- **Target Retention:** Schedules reviews precisely before recall drops below threshold.
- **Active Recall:** Cloze generation reinforces retrieval practice over passive reading.
- **Comprehension Gate:** Feynman checks catch missing causal links in explanations.
- **Smooth Pacing:** PID controller avoids abrupt ZPD difficulty oscillations.
- **Offline Study:** Zero cloud sync or external LLM API required.
- **MCP Tutor Ready:** `mnemosyne-mcp` exposes curricula and review queues to agents.
- **Anki Complement:** Use `Anki` for mobile/desktop flashcard sync and UI.
- **PKM Complement:** Use `Obsidian`/`Logseq` for long-form human notes.
- **aporia Complement:** Use `aporia` for lightweight MIT competency-DAG unlocking.
- **Py-FSRS Complement:** Use `py-fsrs` / `fsrs-rs` for personal revlog optimization.
- **Zero Runtime Deps:** Pure Python 3.11+ standard library.
- **Mutation Coverage:** `mutmut` targets `src/mnemosyne`.
- **Strict Typing:** `mypy --strict` verified with `py.typed`.
- **Ruff Rules:** `E`, `F`, `I`, `UP`, `B`, `SIM`, `RUF` enforced.
- **License Posture:** `Apache-2.0` with `LICENSE-COMMERCIAL.md` and `NOTICE`.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Source Verification:** Links verified against GitHub and arXiv.

