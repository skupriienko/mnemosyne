"""Adaptive Learning, Feynman Evaluator, Cloze, ZPD Pacer & FSRS Scheduler."""

from pals_protege_mnemosyne_pacer.engine import (
    ENGINE_VERSION,
    compute_canonical_receipt,
    evaluate_feynman_explanation,
    generate_cloze_challenges,
    schedule_fsrs_review,
    step_zpd_pacer,
    synthesize_curriculum,
    verify_canonical_receipt,
)
from pals_protege_mnemosyne_pacer.license_guard import (
    LicenseError,
    LicenseStatus,
    check_license,
    require_license,
)
from pals_protege_mnemosyne_pacer.models import (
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
