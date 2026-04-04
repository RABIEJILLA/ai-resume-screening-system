# AI Resume Screening System

An AI-powered resume screening system that ranks candidates using semantic similarity, NLP-based skill extraction, and vector search.

---

## Overview

This system automates candidate screening by analyzing resumes against a job description. It uses embeddings to capture semantic meaning and combines it with skill matching for accurate ranking.

---

## Features

- Resume parsing from PDF files  
- Semantic similarity using embeddings  
- Skill extraction using NLP  
- Hybrid ranking (semantic similarity + skill overlap)  
- Fast vector search using FAISS  
- Interactive dashboard (Streamlit)  
- Backend API using FastAPI  
- SQLite database for storing results  
- Daily resume processing limit  

---

## Architecture

Job Description + Resumes  
↓  
Text Extraction  
↓  
Skill Extraction (NLP)  
↓  
Embedding Generation  
↓  
Semantic Similarity  
↓  
Hybrid Scoring  
↓  
Vector Search (FAISS)  
↓  
Results Display (Frontend)

---

## Tech Stack

- Python  
- FastAPI  
- Streamlit  
- FAISS  
- Sentence Transformers  
- spaCy  
- SQLite  

---

## Installation

Clone the repository:
# AI Resume Screening System

An AI-powered resume screening system that ranks candidates using semantic similarity, NLP-based skill extraction, and vector search.

---

## Overview

This system automates candidate screening by analyzing resumes against a job description. It uses embeddings to capture semantic meaning and combines it with skill matching for accurate ranking.

---

## Features

- Resume parsing from PDF files  
- Semantic similarity using embeddings  
- Skill extraction using NLP  
- Hybrid ranking (semantic similarity + skill overlap)  
- Fast vector search using FAISS  
- Interactive dashboard (Streamlit)  
- Backend API using FastAPI  
- SQLite database for storing results  
- Daily resume processing limit  

---

## Architecture

Job Description + Resumes  
↓  
Text Extraction  
↓  
Skill Extraction (NLP)  
↓  
Embedding Generation  
↓  
Semantic Similarity  
↓  
Hybrid Scoring  
↓  
Vector Search (FAISS)  
↓  
Results Display (Frontend)

---

## Tech Stack

- Python  
- FastAPI  
- Streamlit  
- FAISS  
- Sentence Transformers  
- spaCy  
- SQLite  

---

## Installation

Clone the repository:
git clone https://github.com/Rabie69/ai-resume-screening-system.git

cd ai-resume-screening-system
git clone https://github.com/Rabie69/ai-resume-screening-system.git

cd ai-resume-screening-system
Create virtual environment:
python -m venv .venv
.venv\Scripts\activate

install dependancies :
pip install -r requirements.txt

---

## Run the Application

### Run Backend (FastAPI)

---

## Run the Application

### Run Backend (FastAPI)

---

## Run the Application

### Run Backend (FastAPI)
uvicorn backend.main:app --reload
### Run Frontend (Streamlit)
streamlit run app.py

---

## Project Structure

---

├── backend/
│ └── main.py
├── src/
│ ├── embedding.py
│ ├── similarity.py
│ ├── skills.py
│ ├── ingestion.py
│ ├── explainer.py
│ ├── vector_store.py
│ └── database.py
├── data/
├── app.py
├── requirements.txt
└── README.md


---

## Use Cases

- Resume screening and ranking  
- Candidate shortlisting  
- AI-assisted recruitment  
- Semantic document search  

---

## Author

Muhammad Rabie Jilani