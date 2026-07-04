"""
=========================================================
Ordinex AI Compliance Engine
Module: Named Entity Recognition (NER)
Author: Team Ordinex
=========================================================

This module uses spaCy to identify important entities
such as countries, organizations, dates, and laws.
"""

import spacy

# =========================================================
# Load spaCy Model
# =========================================================

print("Loading spaCy model...")

nlp = spacy.load("en_core_web_sm")

print("spaCy model loaded successfully!\n")


# =========================================================
# Extract Named Entities
# =========================================================

def extract_entities(text: str):
    """
    Extract named entities from text.

    Parameters:
        text (str)

    Returns:
        list
    """

    doc = nlp(text)

    entities = []

    for entity in doc.ents:

        entities.append({

            "text": entity.text,

            "label": entity.label_

        })

    return entities


# =========================================================
# Main
# =========================================================

def main():

    sample_text = """
    The DPDP Act applies in India from August 2023.

    RBI issued new regulations.

    Microsoft stores customer data in Singapore.
    """

    entities = extract_entities(sample_text)

    print("=" * 60)

    for entity in entities:

        print(entity)

    print("=" * 60)


if __name__ == "__main__":
    main()