import re


def clean_text(text: str) -> str:
    """Clean and normalize input text."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = text.replace("\x00", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def validate_text(text: str) -> str:
    """Validate text before summarization."""
    cleaned = clean_text(text)

    if not cleaned:
        raise ValueError("Please provide some text to summarize.")

    if len(cleaned.split()) < 10:
        raise ValueError("Please provide at least 10 words.")

    return cleaned
