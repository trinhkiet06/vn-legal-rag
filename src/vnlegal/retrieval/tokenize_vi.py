from pyvi import ViTokenizer


def tokenize(text: str) -> list[str]:
    """Tách một đoạn tiếng Việt thành list từ để đưa vào BM25."""
    tokenized_text = ViTokenizer.tokenize(text)

    normalized_text = tokenized_text.lower()

    tokens = normalized_text.split()

    cleaned_tokens = [
        token for token in tokens if any(char.isalnum() for char in token)
    ]

    return cleaned_tokens
