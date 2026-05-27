skills_db = [
    "python",
    "java",
    "html",
    "css",
    "javascript",
    "sql",
    "firebase",
    "machine learning",
    "fastapi"
]

def extract_skills(text):

    found_skills = []

    for skill in skills_db:

        if skill in text:
            found_skills.append(skill)

    return found_skills