from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware

from app.resume_extractor import extract_text_from_pdf
from app.matcher import calculate_fit_score
from app.enhancer import enhance_bullet
from app.pdf_generator import generate_pdf
from app.skill_matcher import extract_required_skills, calculate_skill_percentage

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile,
    job_description: str = Form(...)
):
    resume_text = extract_text_from_pdf(resume.file)

    # Overall Fit Score
    score, matched_keywords = calculate_fit_score(resume_text, job_description)

    # Skill-wise analysis
    required_skills = extract_required_skills(job_description)
    skill_percentages = calculate_skill_percentage(resume_text, required_skills)

    # Enhance resume text (offline)
    enhanced_lines = []
    for line in resume_text.split("\n"):
        enhanced_lines.append(enhance_bullet(line))

    final_text = "\n".join(enhanced_lines)

    pdf_path = generate_pdf(final_text)

    return {
        "fit_score": score,
        "matched_keywords": matched_keywords[:10],
        "skill_percentages": skill_percentages,
        "pdf_saved_at": pdf_path
    }
