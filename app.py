import streamlit as st
import tempfile
import os

from src.embedding import embed_text
from src.similarity import cosine_similarity
from src.skills import extract_skills
from src.explainer import explain_match
from src.ingestion import load_resumes
from src.vector_store import VectorStore

from src.database import (
    init_db,
    save_resume,
    cleanup_old_resumes,
    get_today_resume_count
)

# -----------------------------
# System initialization
# -----------------------------

init_db()
cleanup_old_resumes()

vector_store = VectorStore()

st.set_page_config(page_title="AI Resume Screening", layout="wide")

st.title("AI Resume Screening System")

st.write(
    "Upload a job description and resumes. "
    "The system ranks candidates using semantic similarity, skill matching, and vector search."
)

# -----------------------------
# Job Description
# -----------------------------

jd = st.text_area("Paste Job Description")

# -----------------------------
# Upload resumes
# -----------------------------

uploaded_files = st.file_uploader(
    "Upload Resume PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

# -----------------------------
# Daily processing limit
# -----------------------------

today_count = get_today_resume_count()

st.write(f"Resumes processed today: {today_count}/200")

if today_count >= 200:
    st.error("Daily resume processing limit reached (200).")
    st.stop()

# -----------------------------
# Analyze button
# -----------------------------

if st.button("Analyze Candidates"):

    if not jd:
        st.warning("Please enter a job description.")
        st.stop()

    if not uploaded_files:
        st.warning("Please upload at least one resume.")
        st.stop()

    jd_vector = embed_text(jd)
    jd_skills = extract_skills(jd)

    results = []

    with tempfile.TemporaryDirectory() as tmpdir:

        for file in uploaded_files:

            file_path = os.path.join(tmpdir, file.name)

            with open(file_path, "wb") as f:
                f.write(file.read())

        resumes = load_resumes(tmpdir)

        for resume in resumes:

            resume_text = resume["content"]

            resume_vector = embed_text(resume_text)

            if resume["name"] not in vector_store.resume_names:
                vector_store.add_vector(resume_vector, resume["name"])

            semantic_score = (cosine_similarity(jd_vector, resume_vector) + 1) / 2

            resume_skills = extract_skills(resume_text)

            skill_overlap = len(set(jd_skills) & set(resume_skills))

            skill_score = skill_overlap / max(len(jd_skills), 1)

            final_score = float((0.7 * semantic_score) + (0.3 * skill_score))

            save_resume(resume["name"], final_score)

            results.append((resume["name"], final_score, resume_skills))

    results.sort(key=lambda x: x[1], reverse=True)

# -----------------------------
# Recruiter dashboard
# -----------------------------

    st.subheader("Candidate Ranking")

    best_candidate = results[0]

    best_name = best_candidate[0]
    best_score = float(best_candidate[1])
    best_skills = best_candidate[2]

    st.success(f"🏆 Top Candidate: {best_name} — {int(best_score*100)}% match")

    st.progress(best_score)

    st.write("Matched Skills:", best_skills)

    st.divider()

# -----------------------------
# Ranking table
# -----------------------------

    table_data = []

    for name, score, skills in results:

        score = float(score)
        percent = int(score * 100)

        table_data.append({
            "Candidate": name,
            "Match Score (%)": percent,
            "Skills Found": ", ".join(skills)
        })

    st.table(table_data)

# -----------------------------
# Detailed explanations
# -----------------------------

    st.subheader("Candidate Analysis")

    for name, score, skills in results:

        score = float(score)
        percent = int(score * 100)

        explanation = explain_match(jd_skills, skills)

        with st.expander(f"{name} — {percent}% match"):

            st.progress(score)

            st.write("Skills Detected:", skills)

            st.text(explanation)

# -----------------------------
# Vector Search
# -----------------------------

    st.subheader("Top Candidates (Vector Search)")

    search_results = vector_store.search(jd_vector, k=5)

    for name, distance in search_results:

        distance = float(distance)

        st.write(f"{name} — Vector distance: {round(distance,3)}")