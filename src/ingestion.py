import os
from pypdf import PdfReader


def load_job_description(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def load_resumes(directory):
    resumes = []

    for file in os.listdir(directory):
        if file.endswith(".pdf"):
            file_path = os.path.join(directory, file)
            reader = PdfReader(file_path)

            text = ""
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted

            resumes.append({
                "name": file.replace(".pdf", ""),
                "content": text
            })

    return resumes