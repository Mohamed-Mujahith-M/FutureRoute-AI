from ml.career_model import predict_career

career_data = {

    "Data Science": {
        "skills": [
            "python",
            "machine learning",
            "sql"
        ]
    },

    "Python Developer": {
        "skills": [
            "python",
            "fastapi",
            "sql"
        ]
    },

    "Java Developer": {
        "skills": [
            "java",
            "spring",
            "sql"
        ]
    },

    "Web Designing": {
        "skills": [
            "html",
            "css",
            "javascript"
        ]
    },

    "DevOps Engineer": {
        "skills": [
            "docker",
            "linux",
            "aws"
        ]
    }
}

def recommend_career(user_skills, resume_text):

    recommendations = []

    # AI Prediction
    predicted_career = predict_career(resume_text)

    for career, data in career_data.items():

        required_skills = data["skills"]

        matched_skills = []

        for skill in required_skills:

            if skill in user_skills:

                matched_skills.append(skill)

        match_percentage = int(

            (len(matched_skills) / len(required_skills)) * 100
        )

        if match_percentage > 0:

            missing_skills = list(

                set(required_skills) - set(user_skills)
            )

            recommendations.append({

                "career": career,

                "match_percentage": match_percentage,

                "matched_skills": matched_skills,

                "missing_skills": missing_skills
            })

    # AI Predicted Career add pannum
    recommendations.insert(0, {

        "career": predicted_career,

        "match_percentage": 95,

        "matched_skills": user_skills,

        "missing_skills": []
    })

    return recommendations