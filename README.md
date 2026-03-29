# AI Resume Screening System

An AI-powered resume screening application that ranks candidates based on semantic similarity and skill matching.

The system processes job descriptions and resumes, converts them into vector embeddings, and evaluates candidates using a hybrid scoring approach.

---

## Overview

This project demonstrates how modern NLP and vector search techniques can be used to automate resume screening.

It combines semantic understanding with structured skill matching to produce more relevant candidate rankings compared to traditional keyword-based systems.

---

## Features

- Resume parsing from PDF files  
- Semantic similarity using embeddings  
- Skill extraction from text  
- Hybrid ranking (semantic similarity + skill overlap)  
- Fast vector search using FAISS  
- Interactive web interface using Streamlit  
- SQLite database for storing candidate results  
- Daily resume processing limit  

---

## How It Works

1. Job description and resumes are converted into vector embeddings  
2. Cosine similarity is used to measure semantic relevance  
3. Skills are extracted and compared between job description and resumes  
4. Final score is calculated using:Final Score = 0.7 × Semantic Similarity + 0.3 × Skill Overlap
5. Candidates are ranked and displayed in the dashboard  

---

## Tech Stack

- Python  
- Streamlit  
- FAISS  
- Sentence Transformers  
- spaCy  
- SQLite  

---

## Installation

Clone the repository:git clone https://github.com/YOUR_USERNAME/ai-resume-screening-system.git

cd ai-resume-screening-system

Create a virtual environment:
python -m venv .venv
.venv\Scripts\activate

Install dependencies:
pip install -r requirements.txt


---

## Run the Application
streamlit run app.py

Open in browser:
http://localhost:8501

---

## Project Structure
├── app.py
├── requirements.txt
├── README.md
├── data/
├── src/
│ ├── embedding.py
│ ├── similarity.py
│ ├── skills.py
│ ├── ingestion.py
│ ├── explainer.py
│ ├── vector_store.py
│ └── database.py

---

## Notes

- The `.env` file is excluded for security reasons  
- The FAISS index is currently in-memory and resets on restart  
- Do not upload real resumes containing sensitive information  

---

## Use Cases

- Resume filtering and ranking  
- Candidate shortlisting  
- Semantic document search  
- AI-assisted recruitment workflows  

---

## Author

Muhammad Rabie Jilani
