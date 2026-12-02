from app.resume_information_extractor import extract_resume_information

resume = """
Anupam Samanta

B.Tech in Information Technology.

I have 2 years of experience in software development.

I completed projects using Python, Java and React.
"""

result = extract_resume_information(resume)

print("EXPERIENCE:")
print(result["experience"])

print("\nEDUCATION:")
print(result["education"])

print("\nNAMED ENTITIES:")
print(result["entities"])
