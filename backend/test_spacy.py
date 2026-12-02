
import spacy

# Load the English NLP model
nlp = spacy.load("en_core_web_sm")

# Sample resume sentence
text = """
I have 2 years of experience in Python,
Java, React and SQL development.
"""

# Process the text
doc = nlp(text)

# Display individual tokens
print("Tokens:")

for token in doc:
    print(token.text)

# Display nouns
print("\nNouns:")

for token in doc:
    if token.pos_ == "NOUN":
        print(token.text)

# Display named entities
print("\nNamed Entities:")

for entity in doc.ents:
    print(entity.text, entity.label_)
