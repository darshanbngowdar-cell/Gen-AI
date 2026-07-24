from validators_llm_guard.validators.base_validator import BaseValidator


class GrammarValidator(BaseValidator):
    """
    Validates grammar using LanguageTool.
    """

    def __init__(self):

        super().__init__("grammar")

        self.grammar_checker = (
            self.model_registry.get_model("grammar")
        )

        self.max_errors = self.config["max_errors"]

        self.ignore_rules = set(
            self.config.get("ignore_rules", [])
        )

        self.ignore_categories = set(
            self.config.get("ignore_categories", [])
        )

    def _validate(self, text):

        matches = self.grammar_checker.check(text)

        valid_matches = []

        for match in matches:

            if match.ruleId in self.ignore_rules:
                continue

            if match.category in self.ignore_categories:
                continue

            valid_matches.append(match)

        error_count = len(valid_matches)

        if error_count > self.max_errors:

            return self.failure(
                reason=f"Grammar contains {error_count} errors.",
                score=float(error_count),
                metadata={
                    "errors": error_count
                }
            )

        return self.success(
            score=float(error_count),
            metadata={
                "errors": error_count
            }
        )