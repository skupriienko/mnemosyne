"""Adaptive Learning, Feynman Evaluator, Cloze, ZPD Pacer & FSRS Scheduler."""

from mnemosyne.engine import (
    ENGINE_VERSION,
    compute_canonical_receipt,
    evaluate_feynman_explanation,
    generate_cloze_challenges,
    schedule_fsrs_review,
    step_zpd_pacer,
    synthesize_curriculum,
    verify_canonical_receipt,
)
from mnemosyne.license_guard import (
    LicenseError,
    LicenseStatus,
    check_license,
    require_license,
)
from mnemosyne.models import (
    ClozeChallenge,
    CurriculumPlan,
    FeynmanReport,
    FsrsSchedule,
    PacerStep,
    SkillNode,
)

__all__ = [
    "ENGINE_VERSION",
    "ClozeChallenge",
    "CurriculumPlan",
    "FeynmanReport",
    "FsrsSchedule",
    "LicenseError",
    "LicenseStatus",
    "PacerStep",
    "SkillNode",
    "check_license",
    "compute_canonical_receipt",
    "evaluate_feynman_explanation",
    "generate_cloze_challenges",
    "require_license",
    "schedule_fsrs_review",
    "step_zpd_pacer",
    "synthesize_curriculum",
    "verify_canonical_receipt",
]

__version__ = "0.1.2"
