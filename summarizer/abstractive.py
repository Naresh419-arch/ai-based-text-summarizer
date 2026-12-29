import re
import torch
from transformers import pipeline

MODEL_NAME = "facebook/bart-large-cnn"
MAX_INPUT_TOKENS = 900

_summarizer = None


def load_model():
    """Load BART model only once."""
    global _summarizer

    if _summarizer is None:
        device = 0 if torch.cuda.is_available() else -1

        _summarizer = pipeline(
            "summarization",
            model=MODEL_NAME,
            device=device
        )

    return _summarizer


def split_bart_chunks(text, tokenizer):
    """Split text into tokenizer-aware chunks with sentence overlap."""

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    sentences = [s.strip() for s in sentences if s.strip()]

    chunks = []
    current_sentences = []
    current_tokens = 0

    for sentence in sentences:
        sentence_tokens = len(
            tokenizer.encode(sentence, add_special_tokens=False)
        )

        # Split unusually long individual sentences.
        if sentence_tokens > MAX_INPUT_TOKENS:
            words = sentence.split()
            pieces = []
            current_piece = []

            for word in words:
                candidate = " ".join(current_piece + [word])
                token_count = len(
                    tokenizer.encode(candidate, add_special_tokens=False)
                )

                if current_piece and token_count > MAX_INPUT_TOKENS:
                    pieces.append(" ".join(current_piece))
                    current_piece = [word]
                else:
                    current_piece.append(word)

            if current_piece:
                pieces.append(" ".join(current_piece))

            sentence_parts = pieces
        else:
            sentence_parts = [sentence]

        for part in sentence_parts:
            part_tokens = len(
                tokenizer.encode(part, add_special_tokens=False)
            )

            if current_sentences and current_tokens + part_tokens > MAX_INPUT_TOKENS:
                chunks.append(" ".join(current_sentences))

                # Keep the previous sentence as overlap when possible.
                previous = current_sentences[-1]
                previous_tokens = len(
                    tokenizer.encode(previous, add_special_tokens=False)
                )

                if previous_tokens + part_tokens <= MAX_INPUT_TOKENS:
                    current_sentences = [previous]
                    current_tokens = previous_tokens
                else:
                    current_sentences = []
                    current_tokens = 0

            current_sentences.append(part)
            current_tokens += part_tokens

    if current_sentences:
        chunks.append(" ".join(current_sentences))

    return chunks


def _summarize_piece(summarizer, text, length):
    """Summarize one piece of text."""

    length_settings = {
        "short": (30, 60),
        "medium": (60, 120),
        "long": (100, 180)
    }

    min_length, max_length = length_settings[length]

    result = summarizer(
        text,
        max_length=max_length,
        min_length=min_length,
        do_sample=False,
        truncation=True
    )

    return result[0]["summary_text"]


def abstractive_summary(text, length="medium"):
    """Generate a BART summary using chunking and map-reduce."""

    if length not in ("short", "medium", "long"):
        raise ValueError("Length must be short, medium, or long.")

    summarizer = load_model()
    tokenizer = summarizer.tokenizer

    chunks = split_bart_chunks(text, tokenizer)

    # Map: summarize each input chunk.
    summaries = [
        _summarize_piece(summarizer, chunk, length)
        for chunk in chunks
    ]

    # Reduce: combine summaries until the result fits one input chunk.
    while len(summaries) > 1:
        combined = " ".join(summaries)
        reduction_chunks = split_bart_chunks(combined, tokenizer)

        if len(reduction_chunks) == len(summaries):
            # Ensure progress if the combined summaries cannot be reduced.
            reduction_chunks = [
                " ".join(summaries[i:i + 2])
                for i in range(0, len(summaries), 2)
            ]

        summaries = [
            _summarize_piece(summarizer, chunk, length)
            for chunk in reduction_chunks
        ]

    return summaries[0]
