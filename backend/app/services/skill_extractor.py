"""
Skill Extractor Service

This module extracts matched and missing skills by comparing
the resume with the job description.
"""

# Master skill list
SKILLS = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "FastAPI",
    "React",
    "Git",
    "Docker",
    "AWS",
    "MongoDB",
    "PostgreSQL",
    "HTML",
    "CSS",
    "JavaScript"
]


def extract_skills(resume_text: str, job_description: str):
    """
    Returns:
        matched_skills
        missing_skills
    """

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    matched_skills = []
    missing_skills = []

    for skill in SKILLS:

        skill_lower = skill.lower()

        if skill_lower in job_description:

            if skill_lower in resume_text:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

    return matched_skills, missing_skills