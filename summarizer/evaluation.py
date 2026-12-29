import time
from rouge_score import rouge_scorer

def calculate_metrics(original_text, summary, execution_time):
    """Calculate summary statistics and performance metrics."""

    original_words = len(original_text.split())
    summary_words = len(summary.split())

    if original_words == 0:
        raise ValueError("Original text cannot be empty.")

    compression_ratio = summary_words / original_words
    compression_percentage = (1 - compression_ratio) * 100

    return {
        "original_words": original_words,
        "summary_words": summary_words,
        "compression_ratio": round(compression_ratio, 4),
        "compression_percentage": round(compression_percentage, 2),
        "execution_time": round(execution_time, 2)
    }

def calculate_rouge(reference_summary, generated_summary):
    """Calculate ROUGE-1, ROUGE-2 and ROUGE-L scores."""

    if not reference_summary.strip():
        raise ValueError("Reference summary cannot be empty.")

    if not generated_summary.strip():
        raise ValueError("Generated summary cannot be empty.")

    scorer = rouge_scorer.RougeScorer(
        ["rouge1", "rouge2", "rougeL"],
        use_stemmer=True
    )

    scores = scorer.score(reference_summary, generated_summary)

    return {
        "ROUGE-1": round(scores["rouge1"].fmeasure, 4),
        "ROUGE-2": round(scores["rouge2"].fmeasure, 4),
        "ROUGE-L": round(scores["rougeL"].fmeasure, 4)
    }
