"""Lightweight Flipped Role assessment primitives.

Scores are observations on a 0-4 rubric, not diagnostic or psychometric measures.
A human educator must interpret them in context.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Iterable


class AssessmentMoment(str, Enum):
    T0_BASELINE = "T0"
    T1_IMMEDIATE = "T1"
    T2_DELAYED = "T2"
    T3_TRANSFER = "T3"


DIMENSIONS = (
    "retrieval",
    "comprehension",
    "explanation",
    "adaptability",
    "retention_transfer",
)


@dataclass(frozen=True)
class FlippedRoleAssessment:
    learner_code: str
    concept_id: str
    moment: AssessmentMoment
    retrieval: int
    comprehension: int
    explanation: int
    adaptability: int
    retention_transfer: int
    supports_used: tuple[str, ...] = ()
    notes: str = ""
    observed_at: str = ""

    def __post_init__(self) -> None:
        if not self.learner_code.strip() or not self.concept_id.strip():
            raise ValueError("learner_code and concept_id must not be empty")
        for name in DIMENSIONS:
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 4:
                raise ValueError(f"{name} must be an integer from 0 to 4")
        if not self.observed_at:
            object.__setattr__(self, "observed_at", datetime.now(timezone.utc).isoformat())

    @property
    def mean_score(self) -> float:
        return sum(getattr(self, name) for name in DIMENSIONS) / len(DIMENSIONS)

    @property
    def percentage_score(self) -> float:
        """Linear display conversion only; not a validated percentage scale."""
        return self.mean_score * 25

    def dimension_scores(self) -> dict[str, int]:
        return {name: getattr(self, name) for name in DIMENSIONS}

    def to_dict(self) -> dict:
        data = asdict(self)
        data["moment"] = self.moment.value
        data["supports_used"] = list(self.supports_used)
        data["mean_score"] = round(self.mean_score, 2)
        data["percentage_score"] = round(self.percentage_score, 1)
        return data


@dataclass(frozen=True)
class ProvisionalProfile:
    label: str
    mean_score: float
    minimum_dimension: int
    transfer_score: int
    rationale: str


def summarize_assessments(
    assessments: Iterable[FlippedRoleAssessment],
) -> dict[str, object]:
    """Summarize observed moments; missing moments are not treated as zero."""
    items = list(assessments)
    if not items:
        raise ValueError("At least one assessment is required")
    grouped: dict[str, list[FlippedRoleAssessment]] = {}
    for item in items:
        grouped.setdefault(item.moment.value, []).append(item)
    return {
        moment: {
            "n": len(records),
            "mean_score": round(sum(r.mean_score for r in records) / len(records), 2),
            "records": [r.to_dict() for r in records],
        }
        for moment, records in sorted(grouped.items())
    }


def provisional_mastery_profile(
    assessment: FlippedRoleAssessment,
    *,
    mean_threshold: float = 2.8,
    minimum_dimension: int = 2,
) -> ProvisionalProfile:
    """Transparent heuristic for demonstrations; educator review is mandatory.

    Defaults are engineering choices, not validated cut-offs. Never use for
    diagnosis or high-stakes decisions.
    """
    if not 0 <= mean_threshold <= 4:
        raise ValueError("mean_threshold must be between 0 and 4")
    if not 0 <= minimum_dimension <= 4:
        raise ValueError("minimum_dimension must be between 0 and 4")
    scores = assessment.dimension_scores()
    min_value = min(scores.values())
    transfer = assessment.retention_transfer
    passes = (
        assessment.mean_score >= mean_threshold
        and min_value >= minimum_dimension
        and transfer >= minimum_dimension
    )
    if passes:
        label = "evidencia_provisional_de_dominio"
        rationale = (
            "Se alcanzan los criterios heurísticos configurados; requiere "
            "confirmación docente y evidencia diferida/transferencia."
        )
    else:
        label = "dominio_no_concluyente"
        rationale = (
            "Al menos un criterio heurístico no se alcanza; revisar barreras, "
            "apoyos y oportunidades de nueva observación."
        )
    return ProvisionalProfile(
        label=label,
        mean_score=round(assessment.mean_score, 2),
        minimum_dimension=min_value,
        transfer_score=transfer,
        rationale=rationale,
    )
