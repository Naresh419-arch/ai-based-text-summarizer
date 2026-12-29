import io
from docx import Document
from reportlab.pdfgen import canvas

from summarizer.preprocess import clean_text, validate_text
from summarizer.extractive import extractive_summary
from summarizer.chunking import split_into_chunks
from summarizer.evaluation import calculate_metrics, calculate_rouge
from summarizer.file_reader import extract_text

SAMPLE_TEXT = """
Renewable energy is important for the modern world.
Solar energy is one of the fastest growing renewable sources.
Wind energy produces electricity using moving air.
Hydropower generates electricity from flowing water.
Renewable energy reduces pollution and dependence on fossil fuels.
Energy storage and grid improvements are important challenges.
"""

def test_clean_text():
    assert clean_text("  Hello   world  ") == "Hello world"

def test_validate_text():
    assert len(validate_text(SAMPLE_TEXT).split()) >= 10

def test_validate_empty_text():
    import pytest
    with pytest.raises(ValueError):
        validate_text("   ")

def test_validate_short_text():
    import pytest
    with pytest.raises(ValueError):
        validate_text("Only five words in this text.")

def test_extractive_summary():
    summary = extractive_summary(SAMPLE_TEXT, num_sentences=3)
    assert summary.strip()
    assert len(summary.split()) <= len(SAMPLE_TEXT.split())

def test_extractive_summary_sentence_count():
    summary = extractive_summary(SAMPLE_TEXT, num_sentences=2)
    assert len(summary.split(". ")) <= 2

def test_chunking():
    chunks = split_into_chunks(SAMPLE_TEXT, max_words=20)
    assert len(chunks) >= 1
    assert all(chunk.strip() for chunk in chunks)

def test_metrics():
    metrics = calculate_metrics(
        SAMPLE_TEXT,
        "Renewable energy reduces pollution.",
        1.25
    )
    assert metrics["original_words"] > 0
    assert metrics["summary_words"] == 4
    assert metrics["execution_time"] == 1.25
    assert 0 <= metrics["compression_percentage"] <= 100

def test_rouge():
    scores = calculate_rouge(
        "Renewable energy reduces pollution.",
        "Renewable energy reduces pollution."
    )
    assert scores["ROUGE-1"] == 1.0
    assert scores["ROUGE-2"] == 1.0
    assert scores["ROUGE-L"] == 1.0

def test_txt_extraction(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text(SAMPLE_TEXT, encoding="utf-8")
    assert "Renewable energy" in extract_text(file_path)

def test_docx_extraction(tmp_path):
    file_path = tmp_path / "sample.docx"
    document = Document()
    document.add_paragraph(SAMPLE_TEXT)
    document.save(file_path)
    assert "Renewable energy" in extract_text(file_path)

def test_pdf_extraction(tmp_path):
    file_path = tmp_path / "sample.pdf"
    pdf = canvas.Canvas(str(file_path))
    pdf.drawString(50, 750, "Renewable energy reduces pollution.")
    pdf.save()
    assert "Renewable energy" in extract_text(file_path)

from unittest.mock import patch
from summarizer.engine import summarize_text


def test_llm_fallback():
    with patch(
        "summarizer.engine.llm_summary",
        side_effect=RuntimeError("Simulated API failure")
    ):
        result = summarize_text(SAMPLE_TEXT, method="LLM")

    assert result["fallback_used"] is True
    assert result["summary"].strip()
    assert result["method"] == "LLM"


def test_abstractive_fallback():
    with patch(
        "summarizer.engine.abstractive_summary",
        side_effect=RuntimeError("Simulated model failure")
    ):
        result = summarize_text(SAMPLE_TEXT, method="Abstractive")

    assert result["fallback_used"] is True
    assert result["summary"].strip()


def test_invalid_method():
    import pytest

    with pytest.raises(ValueError, match="Unsupported summarization method"):
        summarize_text(SAMPLE_TEXT, method="Unknown")
