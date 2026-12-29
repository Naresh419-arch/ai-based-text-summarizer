from pathlib import Path
from io import BytesIO
from pypdf import PdfReader
from docx import Document


def read_txt(file_path):
    if hasattr(file_path, "getvalue"):
        content = file_path.getvalue()
        return content.decode("utf-8-sig")

    with open(file_path, "r", encoding="utf-8-sig") as file:
        return file.read()


def read_pdf(file_path):
    source = (
        BytesIO(file_path.getvalue())
        if hasattr(file_path, "getvalue")
        else file_path
    )

    reader = PdfReader(source)
    pages = []

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            pages.append(page_text)

    return "\n".join(pages)


def read_docx(file_path):
    source = (
        BytesIO(file_path.getvalue())
        if hasattr(file_path, "getvalue")
        else file_path
    )

    document = Document(source)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs)


def extract_text(file_path):
    """Extract text from PDF, DOCX, or TXT files."""

    filename = (
        file_path.name
        if hasattr(file_path, "name")
        else str(file_path)
    )

    extension = Path(filename).suffix.lower()

    if extension == ".txt":
        text = read_txt(file_path)
    elif extension == ".pdf":
        text = read_pdf(file_path)
    elif extension == ".docx":
        text = read_docx(file_path)
    else:
        raise ValueError("Only PDF, DOCX, and TXT files are supported.")

    if not text.strip():
        raise ValueError(
            "No readable text found. Scanned PDFs without OCR are not supported."
        )

    return text.strip()
