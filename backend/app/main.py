

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Existing project modules
from app.pdf_parser import extract_text_from_pdf
from app.skills_extractor import extract_skills
from app.job_analyzer import analyze_job_description
from app.matcher import match_resume_with_job
from app.semantic_matcher import calculate_semantic_similarity

# Phase 5 NLP modules
from app.advanced_skill_extractor import extract_advanced_skills
from app.resume_information_extractor import extract_resume_information
from app.nlp_processor import extract_nlp_information


# --------------------------------------------------
# 1. CREATE FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="AI Resume and Job Matcher",
    description="AI-powered resume analysis and job matching system",
    version="3.0.0"
)


# --------------------------------------------------
# 2. CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# 3. REQUEST MODELS
# --------------------------------------------------

class TextRequest(BaseModel):
    text: str


class JobDescriptionRequest(BaseModel):
    job_description: str


class MatchRequest(BaseModel):
    resume_text: str
    job_description: str


# --------------------------------------------------
# 4. HOME ENDPOINT
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "AI Resume and Job Matcher API is running",
        "version": "3.0.0"
    }


# --------------------------------------------------
# 5. HEALTH CHECK
# --------------------------------------------------

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Backend is running successfully"
    }


# --------------------------------------------------
# 6. UPLOAD RESUME
# --------------------------------------------------

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_bytes = await file.read()

    try:
        resume_text = extract_text_from_pdf(file_bytes)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to extract PDF text: {str(e)}"
        )

    if not resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in the PDF"
        )

    return {
        "filename": file.filename,
        "resume_text": resume_text,
        "message": "Resume uploaded and text extracted successfully"
    }


# --------------------------------------------------
# 7. BASIC SKILL EXTRACTION
# --------------------------------------------------

@app.post("/extract-skills")
def extract_resume_skills(request: TextRequest):

    skills = extract_skills(request.text)

    return {
        "skills": skills,
        "total_skills": len(skills)
    }


# --------------------------------------------------
# 8. JOB DESCRIPTION ANALYSIS
# --------------------------------------------------

@app.post("/analyze-job")
def analyze_job(request: JobDescriptionRequest):

    result = analyze_job_description(request.job_description)

    return result


# --------------------------------------------------
# 9. BASIC RESUME MATCHING
# --------------------------------------------------

@app.post("/match-resume")
def match_resume(request: MatchRequest):

    resume_skills = extract_skills(request.resume_text)

    job_result = analyze_job_description(
        request.job_description
    )

    job_required_skills = job_result.get(
        "required_skills", []
    )

    matching_result = match_resume_with_job(
        resume_skills,
        job_required_skills
    )

    semantic_score = calculate_semantic_similarity(
        request.resume_text,
        request.job_description
    )

    return {
        "resume_skills": resume_skills,
        "job_required_skills": job_required_skills,
        "matching_result": matching_result,
        "semantic_similarity_score": semantic_score
    }


# --------------------------------------------------
# 10. ADVANCED NLP RESUME MATCHING (PDF)
# --------------------------------------------------

@app.post("/match-resume-pdf")
async def match_resume_pdf(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    # Validate PDF file
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid PDF resume"
        )

    # Read uploaded file
    file_bytes = await file.read()

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    # Extract text from PDF
    try:
        resume_text = extract_text_from_pdf(file_bytes)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"PDF extraction failed: {str(e)}"
        )

    if not resume_text or not resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Could not extract readable text from resume"
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty"
        )

    # ----------------------------------------------
    # ADVANCED SKILL EXTRACTION
    # ----------------------------------------------

    resume_skills = extract_advanced_skills(
        resume_text
    )

    job_required_skills = extract_advanced_skills(
        job_description
    )

    # ----------------------------------------------
    # KEYWORD MATCHING
    # ----------------------------------------------

    matching_result = match_resume_with_job(
        resume_skills,
        job_required_skills
    )

    # ----------------------------------------------
    # SEMANTIC AI SIMILARITY
    # ----------------------------------------------

    semantic_score = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    # ----------------------------------------------
    # EDUCATION, EXPERIENCE & ENTITY EXTRACTION
    # ----------------------------------------------

    resume_information = extract_resume_information(
        resume_text
    )

    # ----------------------------------------------
    # ADDITIONAL NLP PROCESSING
    # ----------------------------------------------

    nlp_information = extract_nlp_information(
        resume_text
    )

    # ----------------------------------------------
    # FINAL RESPONSE
    # ----------------------------------------------

    return {
        "filename": file.filename,
        "resume_skills": resume_skills,
        "job_required_skills": job_required_skills,
        "matching_result": matching_result,
        "semantic_similarity_score": semantic_score,
        "resume_information": resume_information,
        "nlp_information": nlp_information,
        "message": "Resume analyzed successfully using NLP and AI"
    }
