
from app.semantic_matcher import calculate_semantic_similarity

resume = """
I have experience in frontend development,
React, JavaScript, HTML and CSS.
"""

job_description = """
We are looking for a frontend developer
with knowledge of React and JavaScript.
"""

score = calculate_semantic_similarity(
    resume,
    job_description
)

print("Semantic Similarity Score:", score, "%")
