import re


def clean_text(text: str) -> str:
    """
    Clean input text before passing it to the model.

    Parameters
    ----------
    text : str
        Raw user input.

    Returns
    -------
    str
        Cleaned text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Remove leading/trailing whitespace
    text = text.strip()

    # Replace multiple spaces with one
    text = re.sub(r"\s+", " ", text)

    # Remove zero-width spaces
    text = text.replace("\u200b", "")

    return text