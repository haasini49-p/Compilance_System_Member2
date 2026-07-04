"""
=========================================================
Ordinex AI Compliance Engine
Module: Text Extractor
Author: Team Ordinex
=========================================================

This module automatically detects the document type
and extracts text using the appropriate reader.
"""

from pathlib import Path

from pdf_reader import extract_pdf_text
from docx_reader import extract_docx_text


# =========================================================
# Extract Text
# =========================================================

def extract_text(file_path: str) -> str:
    """
    Extracts text from supported document types.

    Supported:
        - PDF
        - DOCX

    Parameters:
        file_path (str)

    Returns:
        str
    """

    path = Path(file_path)

    extension = path.suffix.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    elif extension == ".docx":
        return extract_docx_text(file_path)

    else:
        raise ValueError(f"Unsupported file type: {extension}")


# =========================================================
# Main
# =========================================================

def main():

    sample_file = "Data/Raw/sample_policy.pdf"

    try:

        text = extract_text(sample_file)

        print("=" * 60)
        print(text[:1500])
        print("=" * 60)

    except Exception as e:

        print(e)


if __name__ == "__main__":
    main()