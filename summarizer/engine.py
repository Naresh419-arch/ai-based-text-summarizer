import time

from summarizer.preprocess import validate_text
from summarizer.extractive import extractive_summary
from summarizer.abstractive import abstractive_summary
from summarizer.llm import llm_summary
from summarizer.evaluation import calculate_metrics


def summarize_text(
    text,
    method="Extractive",
    length="medium",
    num_sentences=3,
    output_format="Paragraph",
    tone="Professional",
    temperature=0.3
):
    """Run summarization with automatic fallback support."""

    if method not in ("Extractive", "Abstractive", "LLM"):
        raise ValueError("Unsupported summarization method.")

    original_text = validate_text(text)
    start_time = time.perf_counter()
    fallback_used = False

    try:
        if method == "Extractive":
            summary = extractive_summary(
                original_text,
                num_sentences=num_sentences
            )

        elif method == "Abstractive":
            summary = abstractive_summary(
                original_text,
                length=length
            )

        else:
            summary = llm_summary(
                original_text,
                length=length,
                output_format=output_format,
                tone=tone,
                temperature=temperature
            )

    except Exception:
        if method == "Extractive":
            raise

        summary = extractive_summary(
            original_text,
            num_sentences=num_sentences
        )
        fallback_used = True

    execution_time = time.perf_counter() - start_time

    metrics = calculate_metrics(
        original_text,
        summary,
        execution_time
    )

    return {
        "summary": summary,
        "method": method,
        "fallback_used": fallback_used,
        "metrics": metrics
    }
