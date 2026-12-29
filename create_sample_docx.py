from docx import Document

source = open(
    "sample_data/sample_article.txt",
    encoding="utf-8-sig"
).read()

document = Document()
document.add_heading("Renewable Energy and Its Importance", level=1)
document.add_paragraph(source)
document.save("sample_data/sample_article.docx")

print("Sample DOCX created successfully.")
