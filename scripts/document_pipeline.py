"""
=========================================================
Ordinex AI Compliance Engine
Module: Document Processing Pipeline
Author: Team Ordinex
=========================================================

Pipeline

PDF / DOCX
      ↓
Extract Text
      ↓
Clean Text
      ↓
Clause Extraction
      ↓
Named Entity Recognition
"""

from text_extractor import extract_text
from text_cleaner import clean_text
from clause_extractor import extract_clauses
from ner_processor import extract_entities


# =========================================================
# Process Document
# =========================================================

def process_document(file_path: str):

    # Step 1
    text = extract_text(file_path)

    # Step 2
    cleaned_text = clean_text(text)

    # Step 3
    clauses = extract_clauses(cleaned_text)

    # Step 4
    results = []

    for clause in clauses:

        entities = extract_entities(clause["text"])

        results.append({

            "clause_id": clause["clause_id"],

            "text": clause["text"],

            "entities": entities

        })

    return results


# =========================================================
# Main
# =========================================================

def main():

    sample = "Data/Raw/sample_policy.docx"

    try:

        output = process_document(sample)

        for clause in output:

            print("=" * 60)

            print(f"Clause {clause['clause_id']}")

            print()

            print(clause["text"])

            print()

            print("Entities:")

            print(clause["entities"])

    except Exception as e:

        print(e)


if __name__ == "__main__":
    main()