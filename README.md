# pals-protege-mnemosyne-pacer

Zero-dependency **5-Module Adaptive Learning & Knowledge Retention Suite**:
1. **PALS**: Personalized skill-DAG curriculum synthesizer (cycle detection + topological ordering).
2. **Protege / Feynman (#13)**: Explanation completeness evaluator (concept coverage + causal links + jargon check).
3. **Echo (#52)**: Active-recall cloze challenge generator.
4. **Adaptive Learning Pacer (#140)**: ZPD difficulty PID controller.
5. **Mnemosyne (#135)**: FSRS spaced-repetition stability, retrievability & next-interval scheduler.

## CLI Usage

```bash
pals-protege-mnemosyne-pacer curriculum path/to/skills.json
pals-protege-mnemosyne-pacer fsrs --stability 5.0 --difficulty 4.0 --rating 3 --elapsed-days 4
pals-protege-mnemosyne-pacer-mcp
```

## Verification

```bash
PYTHONPATH=src pytest -W error
ruff check .
mypy --strict src
```
