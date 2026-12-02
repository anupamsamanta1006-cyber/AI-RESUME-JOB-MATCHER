
def match_resume_with_job(
    resume_skills: list,
    required_skills: list
) -> dict:
    """
    Compare resume skills with job-required skills.
    Calculate an initial keyword-based matching score.
    """

    # Handle empty job requirements
    if not required_skills:
        return {
            "matching_score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "extra_skills": [],
            "total_required_skills": 0,
            "total_matched_skills": 0
        }

    # Convert skills to lowercase for comparison
    resume_set = {
        skill.lower() for skill in resume_skills
    }

    required_set = {
        skill.lower() for skill in required_skills
    }

    # Find matched skills
    matched = resume_set.intersection(required_set)

    # Find missing skills
    missing = required_set - resume_set

    # Find extra skills
    extra = resume_set - required_set

    # Calculate matching percentage
    matching_score = (
        len(matched) / len(required_set)
    ) * 100

    # Preserve readable skill names
    resume_names = {
        skill.lower(): skill for skill in resume_skills
    }

    required_names = {
        skill.lower(): skill for skill in required_skills
    }

    return {
        "matching_score": round(matching_score, 2),

        "matched_skills": [
            required_names[skill]
            for skill in sorted(matched)
        ],

        "missing_skills": [
            required_names[skill]
            for skill in sorted(missing)
        ],

        "extra_skills": [
            resume_names[skill]
            for skill in sorted(extra)
        ],

        "total_required_skills": len(required_set),
        "total_matched_skills": len(matched)
    }
