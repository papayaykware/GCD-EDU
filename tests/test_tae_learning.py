import pytest

from gcd_edu.tae_learning import (
    LearningAction,
    LearningObservation,
    SignalKind,
    TAEEngine,
)


def test_significant_exception_recommends_contrast():
    engine = TAEEngine()
    observation = LearningObservation(
        concept_id="requirements",
        expected_rule="check experience and availability",
        learner_response="check salary and location",
        correct=False,
        novelty=0.1,
        relevance=0.95,
        consequence=0.95,
        confidence_in_observation=0.95,
    )
    assessment, action = engine.observe(observation)
    assert assessment.signal == SignalKind.SIGNIFICANT_EXCEPTION
    assert action == LearningAction.CONTRAST


def test_novelty_alone_is_not_significant_exception():
    engine = TAEEngine()
    assessment = engine.assess(LearningObservation(
        concept_id="x",
        expected_rule="",
        learner_response="new content",
        correct=True,
        novelty=0.9,
        relevance=0.1,
        consequence=0.1,
        confidence_in_observation=0.9,
    ))
    assert assessment.signal == SignalKind.NOVELTY


def test_low_confidence_observation_requests_human_review():
    engine = TAEEngine()
    assessment, action = engine.observe(LearningObservation(
        concept_id="x",
        expected_rule="rule one",
        learner_response="rule two",
        correct=False,
        relevance=0.9,
        consequence=0.9,
        confidence_in_observation=0.2,
    ))
    assert assessment.requires_human_review
    assert action == LearningAction.HUMAN_REVIEW


def test_reconfiguration_requires_teacher_approval():
    engine = TAEEngine()
    with pytest.raises(PermissionError):
        engine.confirm_reconfiguration("x", "revised rule", teacher_approved=False)
    engine.confirm_reconfiguration("x", "revised rule", teacher_approved=True)
    assert engine.state["x"].current_rule == "revised rule"
    assert engine.memory[-1].signal == "reconfiguration"


def test_reconfiguration_clears_resolved_misconceptions():
    engine = TAEEngine()
    engine.observe(LearningObservation(
        concept_id="x", expected_rule="valid rule", learner_response="wrong rule",
        correct=False, relevance=0.9, consequence=0.9,
    ))
    assert engine.state["x"].unresolved_misconceptions
    engine.confirm_reconfiguration("x", "valid rule", teacher_approved=True)
    assert engine.state["x"].unresolved_misconceptions == []


def test_delayed_transfer_is_recorded_separately():
    engine = TAEEngine()
    engine.record_delayed_check("x", correct=True, transfer=True)
    assert engine.state["x"].transfer_successes == 1
    assert engine.memory[-1].signal == "delayed_check"


def test_review_schedule_is_one_three_seven_days():
    from datetime import datetime, timezone
    engine = TAEEngine()
    engine.state["x"] = __import__(
        "gcd_edu.tae_learning", fromlist=["LearnerKnowledgeState"]
    ).LearnerKnowledgeState("x")
    start = datetime(2026, 12, 24, tzinfo=timezone.utc)
    dates = engine.review_schedule("x", from_time=start)
    assert [(d - start).days for d in dates] == [1, 3, 7]


def test_export_contains_auditable_memory():
    engine = TAEEngine()
    engine.observe(LearningObservation(
        concept_id="x", expected_rule="A", learner_response="B",
        correct=False, relevance=0.8, consequence=0.8,
    ))
    exported = engine.export_state()
    assert exported["version"] == "0.1.0"
    assert len(exported["memory"]) == 1
