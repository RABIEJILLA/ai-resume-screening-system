import os
import tempfile
from typing import List

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from src.database import (
    cleanup_old_resumes,
    get_today_resume_count,
    init_db,
    save_resume,
)
from src.embedding import embed_text
from src.explainer import explain_match
from src.ingestion import load_resumes
from src.similarity import cosine_similarity
from src.skills import extract_skills

DAILY_LIMIT = 200

app = FastAPI(
    title="AI Resume Screening API",
    description=(
        "Rank candidate resumes against a job description using semantic "
        "similarity and NLP-based skill extraction."
    ),
    version="0.1.0",
)


@app.on_event("startup")
def _startup() -> None:
    init_db()
    cleanup_old_resumes()


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "processed_today": get_today_resume_count(),
        "daily_limit": DAILY_LIMIT,
    }


@app.post("/analyze")
async def analyze(
    job_description: str = Form(...),
    resumes: List[UploadFile] = File(...),
) -> dict:
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="job_description must not be empty")

    if not resumes:
        raise HTTPException(status_code=400, detail="at least one resume file is required")

    today_count = get_today_resume_count()
    if today_count + len(resumes) > DAILY_LIMIT:
        raise HTTPException(
            status_code=429,
            detail=(
                f"Daily limit of {DAILY_LIMIT} resumes would be exceeded "
                f"(currently {today_count})."
            ),
        )

    jd_vector = embed_text(job_description)
    jd_skills = extract_skills(job_description)

    candidates = []

    with tempfile.TemporaryDirectory() as tmpdir:
        for upload in resumes:
            if not upload.filename.lower().endswith(".pdf"):
                raise HTTPException(
                    status_code=400,
                    detail=f"{upload.filename} is not a PDF",
                )
            content = await upload.read()
            with open(os.path.join(tmpdir, upload.filename), "wb") as f:
                f.write(content)

        for resume in load_resumes(tmpdir):
            resume_vector = embed_text(resume["content"])
            semantic_score = (cosine_similarity(jd_vector, resume_vector) + 1) / 2

            resume_skills = extract_skills(resume["content"])
            skill_overlap = len(set(jd_skills) & set(resume_skills))
            skill_score = skill_overlap / max(len(jd_skills), 1)

            final_score = float((0.7 * semantic_score) + (0.3 * skill_score))

            save_resume(resume["name"], final_score)

            candidates.append({
                "name": resume["name"],
                "score": round(final_score, 4),
                "match_percent": int(final_score * 100),
                "skills": resume_skills,
                "explanation": explain_match(jd_skills, resume_skills),
            })

    candidates.sort(key=lambda c: c["score"], reverse=True)

    return {
        "job_skills": jd_skills,
        "candidates": candidates,
    }
