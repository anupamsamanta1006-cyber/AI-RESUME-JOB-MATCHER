
from app.skills_extractor import extract_skills


def analyze_job_description(job_description: str) -> dict:
    """
    Analyze a job description and identify required technical skills.
    """

    if not job_description or not job_description.strip():
        return {
            "required_skills": [],
            "total_required_skills": 0
        }

    # Extract technical skills from job description
    required_skills = extract_skills(job_description)

    return {
        "required_skills": required_skills,
        "total_required_skills": len(required_skills)
    }
