import sqlite3
from datetime import datetime

DB = "resume_db.sqlite"

def init_db():

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS resumes (
        name TEXT,
        score REAL,
        date TEXT
    )
    """)

    conn.commit()

    conn.close()

def save_resume(name, score):

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    c.execute(
        "INSERT INTO resumes VALUES (?, ?, ?)",
        (name, score, today)
    )

    conn.commit()

    conn.close()

def cleanup_old_resumes():

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    c.execute(
        "DELETE FROM resumes WHERE date != ?",
        (today,)
    )

    conn.commit()

    conn.close()

def get_today_resume_count():

    conn = sqlite3.connect(DB)

    c = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    c.execute(
        "SELECT COUNT(*) FROM resumes WHERE date = ?",
        (today,)
    )

    count = c.fetchone()[0]

    conn.close()

    return count