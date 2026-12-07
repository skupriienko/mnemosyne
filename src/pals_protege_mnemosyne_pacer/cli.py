"""Command-line interface for pals-protege-mnemosyne-pacer."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pals_protege_mnemosyne_pacer.engine import (
    ENGINE_VERSION,
    compute_canonical_receipt,
    evaluate_feynman_explanation,
    generate_cloze_challenges,
    schedule_fsrs_review,
    step_zpd_pacer,
    synthesize_curriculum,
)
from pals_protege_mnemosyne_pacer.license_guard import LicenseError, require_license
from pals_protege_mnemosyne_pacer.models import SkillNode


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="pals-protege-mnemosyne-pacer",
        description="5-Module Adaptive Learning & FSRS Retention Suite",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {ENGINE_VERSION}")

    sub = parser.add_subparsers(dest="command", required=True)

    p_curr = sub.add_parser("curriculum", help="Synthesize skill-DAG curriculum from JSON.")
    p_curr.add_argument("file", type=Path, help="Path to skills JSON file.")

    p_feyn = sub.add_parser("feynman", help="Evaluate Feynman explanation completeness.")
    p_feyn.add_argument("file", type=Path, help="Path to JSON with explanation & concepts.")

    p_cloze = sub.add_parser("cloze", help="Generate cloze recall cards from text file.")
    p_cloze.add_argument("file", type=Path, help="Path to notes text file.")
    p_cloze.add_argument("--max-cards", type=int, default=5)

    p_pace = sub.add_parser("pacer", help="Compute ZPD difficulty PID step.")
    p_pace.add_argument("--success-rate", type=float, required=True)
    p_pace.add_argument("--current-diff", type=float, required=True)
    p_pace.add_argument("--target-mastery", type=float, default=0.80)

    p_fsrs = sub.add_parser("fsrs", help="Compute FSRS next review interval.")
    p_fsrs.add_argument("--stability", type=float, required=True)
    p_fsrs.add_argument("--difficulty", type=float, required=True)
    p_fsrs.add_argument("--rating", type=int, choices=[1, 2, 3, 4], required=True)
    p_fsrs.add_argument("--elapsed-days", type=float, required=True)

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        require_license()
    except LicenseError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2

    if args.command == "curriculum":
        try:
            data = json.loads(args.file.read_text(encoding="utf-8"))
            skills = tuple(
                SkillNode(
                    skill_id=str(s["skill_id"]),
                    title=str(s.get("title", s["skill_id"])),
                    prerequisites=tuple(str(p) for p in s.get("prerequisites", [])),
                    mastered=bool(s.get("mastered", False)),
                    estimated_minutes=int(s.get("estimated_minutes", 30)),
                )
                for s in data.get("skills", [])
            )
            plan = synthesize_curriculum(skills).to_dict()
        except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        plan["receipt_sha256"] = compute_canonical_receipt(plan)
        print(json.dumps(plan, indent=2))
        return 0

    if args.command == "feynman":
        try:
            data = json.loads(args.file.read_text(encoding="utf-8"))
            rep = evaluate_feynman_explanation(
                str(data["explanation_text"]),
                tuple(str(c) for c in data.get("required_concepts", [])),
            )
        except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        print(json.dumps(rep.to_dict(), indent=2))
        return 0 if rep.passed else 1

    if args.command == "cloze":
        try:
            txt = args.file.read_text(encoding="utf-8")
            cards = generate_cloze_challenges(txt, max_cards=args.max_cards)
        except (OSError, ValueError) as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        out = {"card_count": len(cards), "cards": [c.to_dict() for c in cards]}
        print(json.dumps(out, indent=2))
        return 0

    if args.command == "pacer":
        try:
            step = step_zpd_pacer(
                success_rate=args.success_rate,
                current_difficulty=args.current_diff,
                target_mastery=args.target_mastery,
            )
        except ValueError as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        print(json.dumps(step.to_dict(), indent=2))
        return 0

    if args.command == "fsrs":
        try:
            sched = schedule_fsrs_review(
                stability=args.stability,
                difficulty=args.difficulty,
                rating=args.rating,
                elapsed_days=args.elapsed_days,
            )
        except ValueError as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        print(json.dumps(sched.to_dict(), indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
