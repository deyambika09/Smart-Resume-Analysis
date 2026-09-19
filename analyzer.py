SKILLS = [
    "python",
    "java",
    "c++",
    "c",
    "sql",
    "mysql",
    "postgresql",
    "html",
    "css",
    "javascript",
    "react",
    "node.js",
    "django",
    "flask",
    "fastapi",
    "git",
    "github",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "excel",
    "power bi",
    "tableau",
    "data analysis",
    "data science"
]


JOB_ROLES = {
    "Python Developer": [
        "python",
        "sql",
        "git",
        "django",
        "flask"
    ],

    "Data Analyst": [
        "python",
        "sql",
        "excel",
        "pandas",
        "numpy",
        "power bi"
    ],

    "Machine Learning Intern": [
        "python",
        "machine learning",
        "pandas",
        "numpy",
        "scikit-learn"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "python",
        "django"
    ],

    "Software Developer": [
        "python",
        "java",
        "sql",
        "git",
        "github"
    ]
}


def detect_skills(text):
    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS:

        if skill.lower() in text_lower:
            found_skills.append(skill)

    return sorted(set(found_skills))


def analyze_resume(text, job_role):

    resume_skills = detect_skills(text)

    required_skills = JOB_ROLES.get(job_role, [])

    matched_skills = []
    missing_skills = []

    for skill in required_skills:

        if skill.lower() in [
            s.lower() for s in resume_skills
        ]:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    if len(required_skills) > 0:
        score = int(
            len(matched_skills) /
            len(required_skills) *
            100
        )
    else:
        score = 0

    return {
        "skills": resume_skills,
        "matched": matched_skills,
        "missing": missing_skills,
        "score": score
    }


def get_job_roles():
    return list(JOB_ROLES.keys())
