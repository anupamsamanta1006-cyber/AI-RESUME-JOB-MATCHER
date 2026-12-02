
import spacy
from spacy.matcher import PhraseMatcher

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

# Technical skill database
SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "TypeScript",
    "HTML",
    "CSS",
    "React",
    "Angular",
    "Node.js",
    "Express.js",
    "SQL",
    "MySQL",
    "MongoDB",
    "PostgreSQL",
    "FastAPI",
    "Django",
    "Flask",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure",
    "Linux",
    "REST API",
    "Data Structures",
    "OOP"
]

# Create phrase matcher
matcher = PhraseMatcher(
    nlp.vocab,
    attr="LOWER"
)

# Convert skills into spaCy patterns
patterns = [
    nlp.make_doc(skill)
    for skill in SKILLS
]

matcher.add("TECHNICAL_SKILLS", patterns)


def extract_advanced_skills(text: str):

    doc = nlp(text)

    matches = matcher(doc)

    extracted_skills = set()

    for match_id, start, end in matches:

        skill = doc[start:end].text

        # Match with original skill database
        for known_skill in SKILLS:
            if skill.lower() == known_skill.lower():
                extracted_skills.add(known_skill)
                break

    return sorted(extracted_skills)
