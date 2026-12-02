import re


# Technical skills database
SKILLS_DATABASE = {
    "Python": ["python"],
    "Java": ["java"],
    "C": ["c"],
    "C++": ["c++"],
    "C#": ["c#"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react", "react.js"],
    "Angular": ["angular"],
    "Node.js": ["node.js", "nodejs"],
    "Express.js": ["express.js", "express"],
    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "PostgreSQL": ["postgresql"],
    "FastAPI": ["fastapi"],
    "Django": ["django"],
    "Flask": ["flask"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Docker": ["docker"],
    "AWS": ["aws", "amazon web services"],
    "Microsoft Azure": ["microsoft azure", "azure"],
    "Linux": ["linux"],
    "REST API": ["rest api", "restful api"],
    "Data Structures": ["data structures", "dsa"],
    "OOP": ["object oriented programming", "oop"]
}


def extract_skills(text: str) -> list:
    """
    Identify technical skills present in the given text.
    """

    if not text:
        return []

    detected_skills = []

    # Convert text to lowercase
    text = text.lower()

    # Check every skill and its aliases
    for skill, aliases in SKILLS_DATABASE.items():

        for alias in aliases:

            # Match complete terms, not partial words
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text):

                detected_skills.append(skill)
                break

    return detected_skills