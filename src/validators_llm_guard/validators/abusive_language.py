from validators_llm_guard.validators.base_validator import BaseValidator
from validators_llm_guard.utils.prediction import Predictor


class AbusiveLanguageValidator(BaseValidator):
    """
    Validates whether the input contains abusive or toxic language.
    """

    def __init__(self):

        super().__init__("abusive_language")

        self.model = self.model_registry.get_model( "abusive_language")

        self.threshold = self.config["threshold"]

        self.block_labels = {
            label.upper()
            for label in self.config["block_labels"]
        }

    def _validate(self, text):

        prediction = Predictor.classify(
            self.model,
            text
        )

        label = prediction["label"].upper()

        score = prediction["score"]

        if (
            label in self.block_labels
            and score >= self.threshold
        ):

            return self.failure(
                reason=f"Detected abusive language ({label}).",
                score=score,
                label=label,
            )

        return self.success(
            score=score,
            label=label,
        )