"""GCD-EDU: reproducible educational adaptation experiments."""

__version__ = "0.1.0"

from .tae_learning import (
    ExceptionAssessment,
    LearningAction,
    LearningObservation,
    LearnerKnowledgeState,
    SignalKind,
    TAEEngine,
)

__all__ = [
    "__version__",
    "ExceptionAssessment",
    "LearningAction",
    "LearningObservation",
    "LearnerKnowledgeState",
    "SignalKind",
    "TAEEngine",
]
