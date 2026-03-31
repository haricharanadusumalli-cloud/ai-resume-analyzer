from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware

from backend.services.parser import parse_resume
from backend.services.jd_parser import parse_jd
from backend.services.matcher import match_resume_jd
from backend.models.feedback_engine import generate_feedback

app = FastAPI()

# CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(file: UploadFile, job_description: str = Form(...)):

    content = await file.read()

    resume_data = parse_resume(content, file.filename)
    jd_data = parse_jd(job_description)

    score, details = match_resume_jd(resume_data, jd_data)

    feedback = generate_feedback(resume_data, jd_data, details)

    return {
        "score": score,
        "details": details,
        "feedback": feedback
    }