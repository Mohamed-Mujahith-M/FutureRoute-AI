from fastapi import APIRouter, UploadFile, File

from services.pdf_service import extract_text_from_pdf

from services.skill_extractor import extract_skills

from services.career_service import recommend_career

router = APIRouter()

@router.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):

    # Extract resume text
    text = extract_text_from_pdf(file)

    # Extract skills
    skills = extract_skills(text)

    # AI recommendation
    careers = recommend_career(skills, text)

    return {

        "skills_found": skills,

        "recommended_careers": careers
    }