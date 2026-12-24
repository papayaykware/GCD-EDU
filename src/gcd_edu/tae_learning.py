"""TAE-Learning v0.1: transparent exception detection and conceptual reconfiguration.

This is an experimental instructional decision-support prototype. Its scores are
operational heuristics, not measurements of a learner's brain or latent cognition.
No decision should be used to diagnose, label, or penalize a learner.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Any, Iterable


class SignalKind(str, Enum):
    NOVELTY = "novelty"
    SURPRISE = "surprise"
    ERROR = "error"
    SIGNIFICANT_EXCEPTION = "significant_exception"
    RECONFIGURATION = "reconfiguration"


class LearningAction(str, Enum):
    CLARIFY = "clarify"
    CONTRAST = "contrast"
    RECONSTRUCT = "reconstruct"
    RETRIEVE = "retrieve"
    TRANSFER = "transfer"
    CONSOLIDATE = "consolidate"
    HUMAN_REVIEW = "human_review"


@dataclass
class LearnerKnowledgeState:
    """A small, revisable record for one concept; values are not psychometric traits."""
    concept_id: str
    current_rule: str = ""
    confidence: float = 0.5
    evidence_count: int = 0
    successful_retrievals: int = 0
    transfer_successes: int = 0
    unresolved_misconceptions: list[str] = field(default_factory=list)
    last_updated: str | None = None

    def __post_init__(self) -> None:
        self.confidence = _clip(self.confidence)
        if self.evidence_count < 0 or self.successful_retrievals < 0:
            raise ValueError("Evidence and retrieval counts cannot be negative.")


@dataclass(frozen=True)
class LearningObservation:
    """One instructional observation supplied by a teacher or learning activity."""
    concept_id: str
    expected_rule: str
    learner_response: str
    correct: bool
    novelty: float = 0.0
    relevance: float = 0.5
    consequence: float = 0.5
    confidence_in_observation: float = 1.0
    context: str = ""
    timestamp: str | None = None

    def __post_init__(self) -> None:
        for name in ("novelty", "relevance", "consequence", "confidence_in_observation"):
            if not 0.0 <= getattr(self, name) <= 1.0:
                raise ValueError(f"{name} must be between 0 and 1.")


@dataclass
class ExceptionAssessment:
    signal: SignalKind
    discrepancy: float
    significance: float
    rationale: str
    requires_human_review: bool = False


@dataclass
class MemoryEvent:
    concept_id: str
    signal: str
    action: str
    rationale: str
    before_rule: str
    after_rule: str
    timestamp: str
    outcome: str = "pending"
    evidence_note: str = ""


@dataclass
class TAEEngine:
    """Rule-based v0.1 engine with explicit thresholds and inspectable decisions."""
    significance_threshold: float = 0.62
    low_observation_confidence: float = 0.55
    state: dict[str, LearnerKnowledgeState] = field(default_factory=dict)
    memory: list[MemoryEvent] = field(default_factory=list)

    def assess(self, observation: LearningObservation) -> ExceptionAssessment:
        """Classify novelty, surprise, error, and meaningful exception separately."""
        discrepancy = _text_discrepancy(
            observation.expected_rule, observation.learner_response
        )
        if observation.novelty >= 0.65:
            signal = SignalKind.NOVELTY
            rationale = "The task or information is new; novelty alone does not imply learning."
        elif discrepancy >= 0.5 and not observation.correct:
            signal = SignalKind.ERROR
            rationale = "The response conflicts with the expected criterion."
        elif discrepancy >= 0.5:
            signal = SignalKind.SURPRISE
            rationale = "A discrepancy is present, but its instructional meaning is not established."
        else:
            signal = SignalKind.SURPRISE if observation.novelty >= 0.35 else SignalKind.ERROR
            rationale = "The observation does not yet establish a meaningful conceptual exception."

        # A significant exception requires discrepancy plus relevance and consequence.
        significance = (
            0.40 * discrepancy
            + 0.25 * observation.relevance
            + 0.20 * observation.consequence
            + 0.15 * observation.confidence_in_observation
        )
        review = observation.confidence_in_observation < self.low_observation_confidence
        if significance >= self.significance_threshold and discrepancy >= 0.35:
            signal = SignalKind.SIGNIFICANT_EXCEPTION
            rationale = (
                "A relevant discrepancy with potential consequences warrants conceptual "
                "review; it is not proof that the learner has reorganized knowledge."
            )
        return ExceptionAssessment(
            signal=signal,
            discrepancy=discrepancy,
            significance=_clip(significance),
            rationale=rationale,
            requires_human_review=review,
        )

    def recommend(self, assessment: ExceptionAssessment) -> LearningAction:
        """Map evidence to a conservative next instructional action."""
        if assessment.requires_human_review:
            return LearningAction.HUMAN_REVIEW
        if assessment.signal == SignalKind.SIGNIFICANT_EXCEPTION:
            return LearningAction.CONTRAST
        if assessment.signal == SignalKind.ERROR:
            return LearningAction.CLARIFY
        if assessment.signal == SignalKind.NOVELTY:
            return LearningAction.RETRIEVE
        if assessment.signal == SignalKind.SURPRISE:
            return LearningAction.RECONSTRUCT
        return LearningAction.RETRIEVE

    def observe(self, observation: LearningObservation) -> tuple[ExceptionAssessment, LearningAction]:
        """Update the concept record and append an auditable event.

        The engine never silently replaces a learner's rule. A proposed replacement
        is recorded only when an explicit, teacher-reviewed revised_rule is supplied
        through confirm_reconfiguration().
        """
        assessment = self.assess(observation)
        action = self.recommend(assessment)
        state = self.state.setdefault(
            observation.concept_id,
            LearnerKnowledgeState(concept_id=observation.concept_id),
        )
        state.evidence_count += 1
        state.last_updated = observation.timestamp or _now()
        if observation.correct:
            state.successful_retrievals += 1
        else:
            if observation.learner_response not in state.unresolved_misconceptions:
                state.unresolved_misconceptions.append(observation.learner_response)

        self.memory.append(MemoryEvent(
            concept_id=observation.concept_id,
            signal=assessment.signal.value,
            action=action.value,
            rationale=assessment.rationale,
            before_rule=state.current_rule,
            after_rule=state.current_rule,
            timestamp=state.last_updated,
            evidence_note=observation.context,
        ))
        return assessment, action

    def confirm_reconfiguration(
        self, concept_id: str, revised_rule: str, *, teacher_approved: bool,
        evidence_note: str = ""
    ) -> None:
        """Commit a conceptual update only after explicit human approval."""
        if not teacher_approved:
            raise PermissionError("A teacher must approve conceptual reconfiguration.")
        if not revised_rule.strip():
            raise ValueError("revised_rule cannot be empty.")
        state = self.state.setdefault(
            concept_id, LearnerKnowledgeState(concept_id=concept_id)
        )
        before = state.current_rule
        state.current_rule = revised_rule.strip()
        state.confidence = min(1.0, state.confidence + 0.1)
        state.last_updated = _now()
        self.memory.append(MemoryEvent(
            concept_id=concept_id,
            signal=SignalKind.RECONFIGURATION.value,
            action=LearningAction.RECONSTRUCT.value,
            rationale="Teacher-approved revision of the recorded conceptual rule.",
            before_rule=before,
            after_rule=state.current_rule,
            timestamp=state.last_updated,
            outcome="teacher_approved",
            evidence_note=evidence_note,
        ))
        state.unresolved_misconceptions.clear()

    def record_delayed_check(
        self, concept_id: str, *, correct: bool, transfer: bool = False
    ) -> None:
        """Record later retrieval/transfer evidence without inferring permanence."""
        state = self.state.setdefault(
            concept_id, LearnerKnowledgeState(concept_id=concept_id)
        )
        if correct:
            state.successful_retrievals += 1
            if transfer:
                state.transfer_successes += 1
        self.memory.append(MemoryEvent(
            concept_id=concept_id,
            signal="delayed_check",
            action=LearningAction.TRANSFER.value if transfer else LearningAction.RETRIEVE.value,
            rationale="Delayed evidence recorded; it does not by itself establish durable mastery.",
            before_rule=state.current_rule,
            after_rule=state.current_rule,
            timestamp=_now(),
            outcome="success" if correct else "needs_review",
        ))

    def review_schedule(
        self, concept_id: str, *, from_time: datetime | None = None
    ) -> list[datetime]:
        """Return transparent default checks at 1, 3, and 7 days after an event."""
        if concept_id not in self.state:
            raise KeyError(concept_id)
        start = from_time or datetime.now(timezone.utc)
        return [start + timedelta(days=days) for days in (1, 3, 7)]

    def export_state(self) -> dict[str, Any]:
        """JSON-serializable snapshot suitable for audit or local storage."""
        return {
            "module": "GCD-EDU-TAE-Learning",
            "version": "0.1.0",
            "states": {key: asdict(value) for key, value in self.state.items()},
            "memory": [asdict(event) for event in self.memory],
        }


def _clip(value: float) -> float:
    return float(max(0.0, min(1.0, value)))


def _text_discrepancy(expected: str, observed: str) -> float:
    """Transparent token-set distance; replace with a validated rubric for real use."""
    a = set(expected.lower().split())
    b = set(observed.lower().split())
    if not a and not b:
        return 0.0
    if not a or not b:
        return 1.0
    return 1.0 - len(a & b) / len(a | b)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def run_demo() -> dict[str, Any]:
    """Small deterministic example for documentation and smoke testing."""
    engine = TAEEngine()
    obs = LearningObservation(
        concept_id="job_offer_requirements",
        expected_rule="check required experience and availability",
        learner_response="check salary and location",
        correct=False,
        novelty=0.2,
        relevance=0.9,
        consequence=0.9,
        confidence_in_observation=0.95,
        context="Synthetic vocational guidance example.",
    )
    assessment, action = engine.observe(obs)
    return {
        "assessment": asdict(assessment),
        "recommended_action": action.value,
        "state": engine.export_state(),
    }
