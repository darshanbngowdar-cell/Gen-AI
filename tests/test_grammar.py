from validators_llm_guard.validators import GrammarValidator

validator = GrammarValidator()


def test_good_grammar():

    result = validator.validate(
        "He is going to school."
    )

    assert result["passed"]


def test_bad_grammar():

    result = validator.validate(
        "He go school yesterday."
    )

    assert not result["passed"]