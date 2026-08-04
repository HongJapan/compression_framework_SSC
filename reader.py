
"""
reader.py

Read PDF files using pypdf.
"""

from pypdf import PdfReader


# ============================================================
# Extract text
# ============================================================

def extract_text(

    pdf_path,

):

    reader = PdfReader(pdf_path)

    pages = []

    for page in reader.pages:

        text = page.extract_text()

        if text:

            pages.append(text)

    return "\n".join(pages)
