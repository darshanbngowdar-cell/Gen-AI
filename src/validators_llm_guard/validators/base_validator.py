from abc import ABC, abstractmethod

from validators_llm_guard.config import ConfigManager
from validators_llm_guard.models import ModelRegistry
from validators_llm_guard.utils.text_utils import clean_text
from validators_llm_guard.schemas import ValidationResult


class BaseValidator(ABC):
    """
    Base class for all guardrails.

    Provides:
    - Configuration access
    - Model registry access
    - Text preprocessing
    - Standard validation workflow
    """

    def __init__(self, guardrail_name: str):

        self.guardrail_name = guardrail_name

        self.config_manager = ConfigManager()

        self.model_registry = ModelRegistry()

        self.config = self.config_manager.get(guardrail_name)

    #########################################################
    # Public API
    #########################################################

    def validate(self, text: str) -> ValidationResult:
        """
        Main validation pipeline.
        """

        text = clean_text(text)

        return self._validate(text)

    #########################################################
    # To be implemented by child classes
    #########################################################

    @abstractmethod
    def _validate(self, text: str) -> ValidationResult:
        """
        Implement validation logic.
        """
        pass

    #########################################################
    # Helper Methods
    #########################################################

    def success(
        self,
        score=None,
        label=None,
        metadata=None
    ):

        return ValidationResult.success(
            validator=self.guardrail_name,
            score=score,
            label=label,
            metadata=metadata,
        )

    def failure(
        self,
        reason,
        score=None,
        label=None,
        metadata=None
    ):

        return ValidationResult.failure(
            validator=self.guardrail_name,
            score=score,
            label=label,
            reason=reason,
            metadata=metadata,
        )