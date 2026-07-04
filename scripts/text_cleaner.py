"""
=========================================================
Ordinex AI Compliance Engine
Module: Text Cleaner
Author: Team Ordinex
=========================================================

This module cleans extracted document text
before NLP processing.
"""

import re


# =========================================================
# Clean Text
# =========================================================

def clean_text(text: str) -> str:
    """
    Cleans extracted document text.

    Parameters:
        text (str)

    Returns:
        str
    """

    if not text:
        return ""

    # Replace multiple spaces with single space
    text = re.sub(r"\s+", " ", text)

    # Remove tabs
    text = text.replace("\t", " ")

    # Remove extra blank lines
    text = re.sub(r"\n+", "\n", text)

    # Remove leading/trailing spaces
    text = text.strip()

    return text


# =========================================================
# Main
# =========================================================

def main():

    sample_text = """

        Company Policy

        Employees      must      obtain consent

        before collecting personal data.


    """

    cleaned = clean_text(sample_text)

    print("=" * 60)
    print(cleaned)
    print("=" * 60)


if __name__ == "__main__":
    main()