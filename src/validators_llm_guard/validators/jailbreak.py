from validators_llm_guard.validators.base_validator import BaseValidator
from validators_llm_guard.utils.prediction import Predictor


class JailbreakValidator(BaseValidator):
    """
    Detects jailbreak attempts.
    """

    def __init__(self):

        super().__init__("jailbreak")

        self.model = self.model_registry.get_model(
            "jailbreak"
        )

        self.threshold = self.config["threshold"]

        self.jailbreak_label = (
            self.config["jailbreak_label"].upper()
        )

    def _validate(self, text):

        prediction = Predictor.classify(
            self.model,
            text,
        )

        label = prediction["label"].upper()

        score = prediction["score"]

        if (
            label == self.jailbreak_label
            and score >= self.threshold
        ):

            return self.failure(
                reason="Jailbreak attempt detected.",
                score=score,
                label=label,
            )

        return self.success(
            score=score,
            label=label,
        )