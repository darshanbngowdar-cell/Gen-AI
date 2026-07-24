from validators_llm_guard.validators import (
    AbusiveLanguageValidator,
    GrammarValidator,
    PromptInjectionValidator,
    TopicRestrictionValidator,
    JailbreakValidator,
)


class GuardrailsAdapter:
    """
    Executes all enabled guardrails sequentially.
    Stops execution as soon as a guardrail fails.
    """

    def __init__(self):

        self.validators = [

            AbusiveLanguageValidator(),

            GrammarValidator(),

            PromptInjectionValidator(),

            TopicRestrictionValidator(),

            JailbreakValidator(),

        ]

    def validate(self, text: str):

        results = []

        for validator in self.validators:

            result = validator.validate(text)

            results.append(result)

            if not result.passed:

                return {
                    "passed": False,
                    "failed_validator": result.validator,
                    "message": result.reason,
                    "results": [
                        r.to_dict()
                        for r in results
                    ]
                }

        return {
            "passed": True,
            "failed_validator": None,
            "message": "All guardrails passed.",
            "results": [
                r.to_dict()
                for r in results
            ]
        }