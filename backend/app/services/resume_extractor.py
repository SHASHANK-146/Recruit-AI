import re

# Import the skill list from skill_extractor.py
from app.services.skill_extractor import SKILLS


def extract_resume_details(resume_text: str):
    """
    Extract Name, Email, Skills and Experience from resume text.
    """

    # -----------------------------
    # Extract Email
    # -----------------------------
    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        resume_text
    )

    email = email_match.group() if email_match else "Not Found"

    # -----------------------------
    # Extract Name
    # (Assume first non-empty line)
    # -----------------------------
    lines = [line.strip() for line in resume_text.split("\n") if line.strip()]

    name = lines[0] if lines else "Unknown"

    # -----------------------------
    # Extract Skills
    # -----------------------------
    skills_found = []

    lower_text = resume_text.lower()

    for skill in SKILLS:
        if skill.lower() in lower_text:
            skills_found.append(skill)

    # -----------------------------
    # Extract Experience
    # -----------------------------
    exp_match = re.search(
        r"\d+\+?\s*(years|year|yrs|yr)",
        resume_text.lower()
    )

    experience = exp_match.group() if exp_match else "Not Mentioned"

    return {
        "name": name,
        "email": email,
        "skills": skills_found,
        "experience": experience
    }