"""
=========================================================
Ordinex AI Compliance Engine
Module: DOCX Reader
Author: Team Ordinex
=========================================================

This module:
1. Opens DOCX documents
2. Extracts text from paragraphs
3. Returns the complete document text
"""

from pathlib import Path
from docx import Document


# =========================================================
# Extract DOCX Text
# =========================================================

def extract_docx_text(docx_path: str) -> str:
    """
    Extracts text from a DOCX file.

    Parameters:
        docx_path (str): Path to the DOCX document.

    Returns:
        str: Complete extracted text.
    """

    document = Document(docx_path)

    text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text.strip())

    return "\n".join(text)


# =========================================================
# Main (Testing)
# =========================================================

def main():

    sample_docx = Path("Data/Raw/sample_policy.docx")

    if not sample_docx.exists():
        print("Sample DOCX not found.")
        return

    text = extract_docx_text(sample_docx)

    print("=" * 60)
    print(text[:1500])
    print("=" * 60)


if __name__ == "__main__":
    main()