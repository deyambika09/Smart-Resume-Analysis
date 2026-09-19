import sqlite3
import os

DB_FOLDER = "database"
DB_NAME = os.path.join(DB_FOLDER, "resume_analysis.db")


def connect_db():
    os.makedirs(DB_FOLDER, exist_ok=True)
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            skills TEXT,
            education TEXT,
            job_role TEXT,
            matched_skills TEXT,
            missing_skills TEXT,
            score INTEGER,
            resume_file TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_resume(
    name,
    email,
    phone,
    skills,
    education,
    job_role,
    matched_skills,
    missing_skills,
    score,
    resume_file
):
    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO resumes
            (
                name,
                email,
                phone,
                skills,
                education,
                job_role,
                matched_skills,
                missing_skills,
                score,
                resume_file
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name,
            email,
            phone,
            skills,
            education,
            job_role,
            matched_skills,
            missing_skills,
            score,
            resume_file
        ))

        conn.commit()

        conn.close()

        return True

    except Exception as e:
        print("Database Save Error:", e)
        return False


def get_all_resumes():

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                name,
                email,
                job_role,
                score,
                created_at
            FROM resumes
            ORDER BY id DESC
        """)

        data = cursor.fetchall()

        conn.close()

        return data

    except Exception as e:
        print("Database Read Error:", e)
        return []
