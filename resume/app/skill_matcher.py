import re
from app.skills import COMMON_SKILLS

def extract_required_skills(job_description):
    jd_text = job_description.lower()
    return [skill for skill in COMMON_SKILLS if skill in jd_text]


def calculate_skill_percentage(resume_text, required_skills):
    import re

    resume_text = resume_text.lower()
    resume_text = re.sub(r"[^a-z0-9\s]", " ", resume_text)
    words = resume_text.split()

    skill_counts = {}
    for skill in required_skills:
        skill_counts[skill] = words.count(skill)

    max_count = max(skill_counts.values()) if skill_counts else 1

    skill_percentages = {}
    for skill, count in skill_counts.items():
        percentage = round((count / max_count) * 100, 2) if max_count else 0
        skill_percentages[skill] = percentage

    return skill_percentages

