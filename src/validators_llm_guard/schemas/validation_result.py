from dataclasses import dataclass, field
from typing import Optional, Dict, Any


@dataclass
class ValidationResult:
    """
    Standard response returned by every validator.
    """

    validator: str

    passed: bool

    score: Optional[float] = None

    label: Optional[str] = None

    reason: Optional[str] = None

    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert ValidationResult into a dictionary.
        """

        return {
            "validator": self.validator,
            "passed": self.passed,
            "score": self.score,
            "label": self.label,
            "reason": self.reason,
            "metadata": self.metadata,
        }

    @classmethod
    def success(
        cls,
        validator: str,
        score: float = None,
        label: str = None,
        metadata: Dict[str, Any] = None,
    ):

        return cls(
            validator=validator,
            passed=True,
            score=score,
            label=label,
            reason=None,
            metadata=metadata or {},
        )

    @classmethod
    def failure(
        cls,
        validator: str,
        reason: str,
        score: float = None,
        label: str = None,
        metadata: Dict[str, Any] = None,
    ):

        return cls(
            validator=validator,
            passed=False,
            score=score,
            label=label,
            reason=reason,
            metadata=metadata or {},
        )