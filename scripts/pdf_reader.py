"""
=========================================================
Ordinex AI Compliance Engine
Module: PDF Reader
Author: Team Ordinex
=========================================================

This module:
1. Opens PDF documents
2. Extracts text from every page
3. Returns the complete document text
"""

from pathlib import Path
import fitz  # PyMuPDF

# =========================================================
# Extract PDF Text
# =========================================================

def extract_pdf_text(pdf_path: str) -> str:
    """
    Extracts text from a PDF file.

    Parameters:
        pdf_path (str): Path to the PDF document.

    Returns:
        str: Complete extracted text.
    """

    pdf = fitz.open(pdf_path)

    text = ""

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text


# =========================================================
# Main (Testing)
# =========================================================

def main():

    sample_pdf = Path("Data/Raw/sample_policy.pdf")

    if not sample_pdf.exists():
        print("Sample PDF not found.")
        return

    text = extract_pdf_text(sample_pdf)

    print("=" * 60)
    print(text[:1500])
    print("=" * 60)


if __name__ == "__main__":
    main()