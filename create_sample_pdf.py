from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

text = open(
    "sample_data/sample_article.txt",
    encoding="utf-8-sig"
).read()

pdf = SimpleDocTemplate("sample_data/sample_article.pdf", pagesize=A4)
styles = getSampleStyleSheet()

story = [
    Paragraph("Renewable Energy and Its Importance", styles["Title"]),
    Spacer(1, 15),
    Paragraph(text.replace("&", "&amp;"), styles["BodyText"])
]

pdf.build(story)

print("Sample PDF created successfully.")
