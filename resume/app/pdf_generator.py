from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import uuid
import os

OUTPUT_DIR = "output/resumes"

# Create folder if not exists
os.makedirs(OUTPUT_DIR, exist_ok=True)


def generate_pdf(text):
    """
    Generate PDF file from enhanced resume text
    """

    filename = f"{uuid.uuid4()}.pdf"
    filepath = os.path.join(OUTPUT_DIR, filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    y = height - 40

    for line in text.split("\n"):
        c.drawString(40, y, line)
        y -= 15

        # New page if text goes out
        if y < 50:
            c.showPage()
            y = height - 40

    c.save()
    return filepath
