from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from ollama import chat
import os
import shutil

from fastapi.middleware.cors import CORSMiddleware
from app.services.resume_extractor import extract_resume_details
from app.services.resume_parser import extract_text_from_pdf
from app.services.ats_engine import calculate_ats_score
from app.services.skill_extractor import extract_skills
from fastapi.middleware.cors import CORSMiddleware

# ===========================
# Create FastAPI App
# ===========================


app = FastAPI(
    title="Recruit AI",
    version="1.0.0",
    description="AI Powered Resume Screening Platform"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ===========================
# Upload Folder
# ===========================

UPLOAD_FOLDER = "app/uploads/resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ===========================
# Request Models
# ===========================

class ATSRequest(BaseModel):
    resume_text: str
    job_description: str


class PromptRequest(BaseModel):
    prompt: str


# ===========================
# Home API
# ===========================

@app.get("/")
def home():
    return {
        "project": "Recruit AI",
        "status": "Running"
    }


# ===========================
# Resume Upload API
# ===========================

@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text_from_pdf(file_path)
    resume_data = extract_resume_details(resume_text)

    return {
        "filename": file.filename,
        "resume": resume_data
    }


# ===========================
# ATS Score API
# ===========================

@app.post("/ats/score")
def ats_score(request: ATSRequest):

    # Calculate semantic ATS score
    score = calculate_ats_score(
        request.resume_text,
        request.job_description
    )

    # Extract matched and missing skills
    matched_skills, missing_skills = extract_skills(
        request.resume_text,
        request.job_description
    )

    # Generate recommendation
    if score >= 80:
        recommendation = "Excellent Match"
    elif score >= 60:
        recommendation = "Good Match"
    elif score >= 40:
        recommendation = "Average Match"
    else:
        recommendation = "Low Match"

    return {
        "ats_score": round(float(score), 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendation": recommendation
    }


# ===========================
# AI Generate API (Ollama)
# ===========================

@app.post("/interview/questions")
def generate_questions(request: PromptRequest):

    
    prompt = f"""
    You are an AI recruiter.
    You are a Senior Technical Interviewer.
    
    Candidate Information:
    {request.prompt}
    
    Generate exactly 5 interview questions.

    Rules:
     - Use only the candidate's skills and the job description.
     - Do not ask unrelated questions.
     - Make the questions suitable for a 1-2 years experienced candidate.

    For each question provide:

    Question:
    Difficulty:
    Expected Answer Points:

    Keep the answers concise.
    """

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "questions": response["message"]["content"]
    }

# ===========================
# Dummy APIs
# ===========================

@app.get("/jobs")
def jobs():
    return {"message": "Jobs API is working"}


@app.get("/candidates")
def candidates():
    return {"message": "Candidates API is working"}


@app.get("/dashboard")
def dashboard():
    return {"message": "Dashboard API is working"}


@app.get("/tests")
def tests():
    return {"message": "Tests API is working"}