
import re
import spacy

nlp = spacy.load("en_core_web_sm")


def extract_experience(text: str):
    patterns = [
        r"(\d+(?:\.\d+)?)\+?\s*years?\s+of\s+experience",
        r"experience\s+of\s+(\d+(?:\.\d+)?)\+?\s*years?",
        r"(\d+(?:\.\d+)?)\+?\s*years?\s+experience"
    ]

    for pattern in patterns:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)

        if matches:
            return {
                "years_of_experience": float(matches[0])
            }

    return {
        "years_of_experience": None
    }


def extract_education(text: str):
    education_keywords = [
        "B.Tech", "B.E.", "BCA", "B.Sc",
        "M.Tech", "MCA", "M.Sc", "MBA",
        "Bachelor of Technology",
        "Bachelor of Computer Applications",
        "Master of Computer Applications"
    ]

    degree_found = []
    text_lower = text.lower()

    for degree in education_keywords:
        if degree.lower() in text_lower:
            degree_found.append(degree)

    fields = [
        "Information Technology",
        "Computer Science",
        "Computer Applications",
        "Electronics",
        "Mechanical Engineering",
        "Electrical Engineering"
    ]

    field_found = []

    for field in fields:
        if field.lower() in text_lower:
            field_found.append(field)

    return {
        "degrees": degree_found,
        "fields_of_study": field_found
    }


def extract_resume_information(text: str):
    doc = nlp(text)

    entities = [
        {
            "text": entity.text,
            "label": entity.label_
        }
        for entity in doc.ents
    ]

    experience = extract_experience(text)
    education = extract_education(text)

    return {
        "experience": experience,
        "education": education,
        "entities": entities
    }
