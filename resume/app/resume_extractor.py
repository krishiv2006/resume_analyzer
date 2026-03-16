import fitz  # PyMuPDF


def extract_text_from_pdf(file):
    """
    Extract all text from uploaded PDF resume
    """
    text = ""
    pdf = fitz.open(stream=file.read(), filetype="pdf")

    for page in pdf:
        text += page.get_text()

    return text

