from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from sqlmodel import Session, select
from app.database import get_db
from app.models import User, StudentProfile, AcademicRecord, TechnicalSkill, SoftSkill, Project
from app.schemas import (
    StudentProfileCreate, StudentProfileRead, 
    AcademicRecordCreate, AcademicRecordRead,
    TechnicalSkillCreate, TechnicalSkillRead,
    SoftSkillCreate, SoftSkillRead,
    ProjectCreate, ProjectRead
)
from app.auth import get_current_user, TokenData
import uuid
import os
from pathlib import Path

# Ensure uploads directory exists
UPLOAD_DIR = Path(__file__).parent.parent.parent / "uploads" / "resumes"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

router = APIRouter(
    prefix="/students",
    tags=["students"]
)

@router.post("/profile", response_model=StudentProfileRead)
async def create_student_profile(
    profile: StudentProfileCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if user exists
    user_stmt = select(User).where(User.email == current_user.email)
    user = db.execute(user_stmt).scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    # Check if profile already exists
    stmt = select(StudentProfile).where(StudentProfile.user_id == user.id)
    existing_profile = db.execute(stmt).scalars().first()
    if existing_profile:
        raise HTTPException(status_code=400, detail="Profile already exists")
    
    db_profile = StudentProfile(**profile.dict(), user_id=user.id)
    db.add(db_profile)
    db.commit()
    db.refresh(db_profile)
    return db_profile

@router.get("/me", response_model=StudentProfileRead)
async def get_my_profile(
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_stmt = select(User).where(User.email == current_user.email)
    user = db.execute(user_stmt).scalars().first()
    
    if not user:
        raise HTTPException(status_code=401, detail="User not found. Please log in again.")
    
    stmt = select(StudentProfile).where(StudentProfile.user_id == user.id)
    profile = db.execute(stmt).scalars().first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile

@router.post("/academic", response_model=AcademicRecordRead)
async def add_academic_record(
    record: AcademicRecordCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_stmt = select(User).where(User.email == current_user.email)
    user = db.execute(user_stmt).scalars().first()
    
    if not user:
        raise HTTPException(status_code=401, detail="User not found. Please log in again.")
        
    stmt = select(StudentProfile).where(StudentProfile.user_id == user.id)
    profile = db.execute(stmt).scalars().first()
    
    if not profile:
         raise HTTPException(status_code=404, detail="Student profile not found")
         
    db_record = AcademicRecord(**record.dict(), student_id=profile.id)
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.post("/skills", response_model=TechnicalSkillRead)
async def add_technical_skill(
    skill: TechnicalSkillCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_stmt = select(User).where(User.email == current_user.email)
    user = db.execute(user_stmt).scalars().first()
    
    if not user:
        raise HTTPException(status_code=401, detail="User not found. Please log in again.")
        
    stmt = select(StudentProfile).where(StudentProfile.user_id == user.id)
    profile = db.execute(stmt).scalars().first()
    
    if not profile:
         raise HTTPException(status_code=404, detail="Student profile not found")

    db_skill = TechnicalSkill(**skill.dict(), student_id=profile.id)
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill

@router.post("/projects", response_model=ProjectRead)
async def add_project(
    project: ProjectCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_stmt = select(User).where(User.email == current_user.email)
    user = db.execute(user_stmt).scalars().first()
    
    if not user:
        raise HTTPException(status_code=401, detail="User not found. Please log in again.")
        
    stmt = select(StudentProfile).where(StudentProfile.user_id == user.id)
    profile = db.execute(stmt).scalars().first()
    
    if not profile:
         raise HTTPException(status_code=404, detail="Student profile not found")

    db_project = Project(**project.dict(), student_id=profile.id)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@router.post("/engagement", response_model=dict)
async def log_engagement(
    # Simple placeholder for engagement data
    data: dict, 
    current_user: TokenData = Depends(get_current_user)
):
    # In a real app, save to EngagementRecord table
    return {"message": "Engagement data logged successfully", "data": data}


@router.post("/resume/upload")
async def upload_resume(
    file: UploadFile = File(...),
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    if file.content_type and file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    # Get user and profile
    user_stmt = select(User).where(User.email == current_user.email)
    user = db.execute(user_stmt).scalars().first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found. Please log in again.")

    stmt = select(StudentProfile).where(StudentProfile.user_id == user.id)
    profile = db.execute(stmt).scalars().first()
    if not profile:
        raise HTTPException(status_code=404, detail="Student profile not found. Please create your profile first.")

    # Save file with unique name
    file_ext = ".pdf"
    file_name = f"{profile.id}_{uuid.uuid4().hex[:8]}{file_ext}"
    file_path = UPLOAD_DIR / file_name

    # Remove old resume if exists
    if profile.resume_link:
        old_file_name = profile.resume_link.split("/")[-1]
        old_path = UPLOAD_DIR / old_file_name
        if old_path.exists():
            old_path.unlink()

    # Write file
    content = await file.read()
    
    # Validate file size (max 10MB)
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File size must be less than 10MB")
    
    with open(file_path, "wb") as f:
        f.write(content)

    # Update profile with resume link
    profile.resume_link = f"/students/resume/download/{file_name}"
    db.commit()
    db.refresh(profile)

    return {
        "message": "Resume uploaded successfully",
        "filename": file.filename,
        "resume_link": profile.resume_link
    }


@router.get("/resume/download/{filename}")
async def download_resume(filename: str):
    file_path = UPLOAD_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Resume file not found")
    return FileResponse(
        path=str(file_path),
        media_type="application/pdf",
        filename=filename
    )

