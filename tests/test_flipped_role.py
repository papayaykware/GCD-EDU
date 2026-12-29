import pytest

from gcd_edu.flipped_role import (
    AssessmentMoment,
    FlippedRoleAssessment,
    provisional_mastery_profile,
    summarize_assessments,
)


def make_assessment(moment=AssessmentMoment.T1_IMMEDIATE, **overrides):
    values = {
        "learner_code": "P001",
        "concept_id": "integer_addition",
        "moment": moment,
        "retrieval": 3,
        "comprehension": 3,
        "explanation": 3,
        "adaptability": 3,
        "retention_transfer": 3,
        "supports_used": ("number_line",),
    }
    values.update(overrides)
    return FlippedRoleAssessment(**values)


def test_assessment_rejects_scores_outside_rubric():
    with pytest.raises(ValueError):
        make_assessment(retrieval=5)


def test_assessment_rejects_boolean_score():
    with pytest.raises(ValueError):
        make_assessment(explanation=True)


def test_mean_and_percentage_are_descriptive():
    assessment = make_assessment(retrieval=4, comprehension=2)
    assert assessment.mean_score == 3.2
    assert assessment.percentage_score == 80.0


def test_profile_requires_transfer_and_minimum_dimensions():
    assessment = make_assessment(
        retrieval=4, comprehension=4, explanation=4,
        adaptability=4, retention_transfer=1,
    )
    assert provisional_mastery_profile(assessment).label == "dominio_no_concluyente"


def test_profile_passes_transparent_heuristic():
    assert provisional_mastery_profile(make_assessment()).label == "evidencia_provisional_de_dominio"


def test_summary_keeps_moments_separate_and_missing_is_not_zero():
    summary = summarize_assessments([
        make_assessment(),
        make_assessment(moment=AssessmentMoment.T2_DELAYED, retrieval=2),
    ])
    assert set(summary) == {"T1", "T2"}
    assert summary["T2"]["n"] == 1
    assert "T0" not in summary


def test_empty_summary_is_rejected():
    with pytest.raises(ValueError):
        summarize_assessments([])


def test_invalid_threshold_is_rejected():
    with pytest.raises(ValueError):
        provisional_mastery_profile(make_assessment(), mean_threshold=4.5)
