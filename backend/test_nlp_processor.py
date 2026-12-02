
from app.nlp_processor import (
    preprocess_text,
    extract_nlp_information
)

resume_text = """
I have 2 years of experience in Python,
Java, React and SQL development.
I completed my B.Tech in Information Technology.
"""

print("PREPROCESSED TEXT:")
print(preprocess_text(resume_text))

print("\nEXTRACTED NLP INFORMATION:")
result = extract_nlp_information(resume_text)

print("Nouns:", result["nouns"])
print("Proper Nouns:", result["proper_nouns"])
print("Entities:", result["entities"])
