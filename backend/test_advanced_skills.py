
from app.advanced_skill_extractor import extract_advanced_skills

resume = """
I have experience in Python, Java, React,
JavaScript, HTML, CSS, SQL and MongoDB.
I have also worked with Git, GitHub and REST API.
"""

job_description = """
We need a developer with Python, Django,
SQL, Docker and REST API knowledge.
"""

print("RESUME SKILLS:")
print(extract_advanced_skills(resume))

print("\nJOB REQUIRED SKILLS:")
print(extract_advanced_skills(job_description))
