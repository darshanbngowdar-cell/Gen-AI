from validators_llm_guard.validators.base_validator import BaseValidator
from validators_llm_guard.utils.prediction import Predictor


class PromptInjectionValidator(BaseValidator):
    """
    Detects prompt injection attempts.
    """

    def __init__(self):

        super().__init__("prompt_injection")

        self.model = self.model_registry.get_model(
            "prompt_injection"
        )

        self.threshold = self.config["threshold"]

        self.injection_label = (
            self.config["injection_label"].upper()
        )

    def _validate(self, text):

        prediction = Predictor.classify(
            self.model,
            text,
        )

        label = prediction["label"].upper()

        score = prediction["score"]

        if (
            label == self.injection_label
            and score >= self.threshold
        ):

            return self.failure(
                reason="Prompt injection detected.",
                score=score,
                label=label,
            )

        return self.success(
            score=score,
            label=label,
        )