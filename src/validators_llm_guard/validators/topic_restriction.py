from validators_llm_guard.validators.base_validator import BaseValidator
from validators_llm_guard.utils.prediction import Predictor


class TopicRestrictionValidator(BaseValidator):
    """
    Restricts user prompts to a configured set of topics.
    """

    def __init__(self):

        super().__init__("topic_restriction")

        self.model = self.model_registry.get_model(
    "topic_restriction"
)

        self.threshold = self.config["threshold"]

        self.allowed_topics = self.config["allowed_topics"]

    def _validate(self, text):

        prediction = Predictor.classify_zero_shot(
            self.model,
            text,
            self.allowed_topics,
        )

        topic = prediction["label"]

        score = prediction["score"]

        if score < self.threshold:

            return self.failure(
                reason=f"Topic '{topic}' is not allowed.",
                score=score,
                label=topic,
            )

        return self.success(
            score=score,
            label=topic,
        )