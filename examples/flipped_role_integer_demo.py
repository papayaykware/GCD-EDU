"""Synthetic demonstration; contains no real learner data."""
from gcd_edu.flipped_role import (
    AssessmentMoment,
    FlippedRoleAssessment,
    provisional_mastery_profile,
    summarize_assessments,
)


def main() -> None:
    records = [
        FlippedRoleAssessment(
            learner_code="SYNTH-01",
            concept_id="integer_addition",
            moment=AssessmentMoment.T0_BASELINE,
            retrieval=1, comprehension=1, explanation=1,
            adaptability=0, retention_transfer=0,
            supports_used=("visual_prompt",),
            notes="Synthetic baseline.",
        ),
        FlippedRoleAssessment(
            learner_code="SYNTH-01",
            concept_id="integer_addition",
            moment=AssessmentMoment.T1_IMMEDIATE,
            retrieval=3, comprehension=3, explanation=3,
            adaptability=2, retention_transfer=2,
            supports_used=("number_line", "stepwise_prompt"),
            notes="Synthetic immediate assessment.",
        ),
    ]
    print("Resumen por momento:")
    print(summarize_assessments(records))
    print("\nPerfil heurístico T1 (no validado):")
    print(provisional_mastery_profile(records[-1]))


if __name__ == "__main__":
    main()
