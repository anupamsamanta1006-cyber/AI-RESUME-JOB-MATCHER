
import spacy

# Load the English NLP model
nlp = spacy.load("en_core_web_sm")


def preprocess_text(text: str):
    """
    Process text using spaCy.
    """

    doc = nlp(text)

    # Remove punctuation and extra spaces
    processed_tokens = [
        token.lemma_.lower()
        for token in doc
        if not token.is_punct and not token.is_space
    ]

    return processed_tokens


def extract_nlp_information(text: str):
    """
    Extract useful NLP information from text.
    """

    doc = nlp(text)

    # Extract nouns
    nouns = [
        token.text
        for token in doc
        if token.pos_ == "NOUN"
    ]

    # Extract proper nouns
    proper_nouns = [
        token.text
        for token in doc
        if token.pos_ == "PROPN"
    ]

    # Extract named entities
    entities = [
        {
            "text": entity.text,
            "label": entity.label_
        }
        for entity in doc.ents
    ]

    return {
        "tokens": preprocess_text(text),
        "nouns": nouns,
        "proper_nouns": proper_nouns,
        "entities": entities
    }
