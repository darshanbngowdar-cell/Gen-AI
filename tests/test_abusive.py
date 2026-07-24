from validators_llm_guard.validators import (
    AbusiveLanguageValidator
)

validator = AbusiveLanguageValidator()


def test_clean_text():

    result = validator.validate(
        "How are you today?"
    )

    assert result["passed"] is True


def test_abusive_text():

    result = validator.validate(
        "You are an idiot."
    )

    assert result["passed"] is False