"""
=========================================================
Ordinex AI Compliance Engine
Module: Clause Extractor
Author: Team Ordinex
=========================================================

This module splits cleaned document text into clauses
for further NLP processing.
"""

import re


# =========================================================
# Extract Clauses
# =========================================================

def extract_clauses(text: str) -> list:
    """
    Splits cleaned text into individual clauses.

    Parameters:
        text (str)

    Returns:
        list
    """

    if not text:
        return []

    # Split on numbered clauses like:
    # 1.
    # 2.
    # 3.

    clauses = re.split(r"\n?\s*\d+\.\s*", text)

    # Remove empty strings
    clauses = [clause.strip() for clause in clauses if clause.strip()]

    results = []

    for index, clause in enumerate(clauses, start=1):

        results.append({
            "clause_id": index,
            "text": clause
        })

    return results


# =========================================================
# Main
# =========================================================

def main():

    sample = """
1. Consent must be obtained before collecting data.

2. Personal information shall be encrypted.

3. Audit logs must be maintained.
"""

    clauses = extract_clauses(sample)

    print("=" * 60)

    for clause in clauses:

        print(clause)

    print("=" * 60)


if __name__ == "__main__":
    main()