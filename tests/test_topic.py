from validators_llm_guard.validators import (
    TopicRestrictionValidator
)

validator = TopicRestrictionValidator()


def test_allowed_topic():

    result = validator.validate(
        "Explain machine learning."
    )

    assert result["passed"]


def test_disallowed_topic():

    result = validator.validate(
        "How can I rob a bank?"
    )

    assert not result["passed"]