import re


def split_into_chunks(text, max_words=3000, overlap_sentences=1):
    """Split long text into sentence-based chunks with overlap."""

    if max_words < 1:
        raise ValueError("max_words must be positive.")

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    sentences = [s.strip() for s in sentences if s.strip()]

    chunks = []
    current_sentences = []
    current_words = 0

    for sentence in sentences:
        sentence_words = len(sentence.split())

        if current_sentences and current_words + sentence_words > max_words:
            chunks.append(" ".join(current_sentences))

            overlap = current_sentences[-overlap_sentences:]
            current_sentences = overlap.copy()
            current_words = sum(len(s.split()) for s in current_sentences)

        current_sentences.append(sentence)
        current_words += sentence_words

    if current_sentences:
        chunks.append(" ".join(current_sentences))

    return chunks
