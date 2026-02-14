from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_db
from app.models import StudentProfile, User, JobRole, ReadinessScore, Recommendation as RecommendationModel
from app.ai_engine.scoring import calculate_readiness_score
from app.ai_engine.gaps import identify_skill_gaps
from app.ai_engine.recommendations import generate_recommendations
from app.schemas import ReadinessScoreRead
from app.auth import get_current_user, TokenData
import uuid


router = APIRouter(
    prefix="/analysis",
    tags=["analysis"]
)

@router.post("/readiness/{student_id}", response_model=dict)
async def analyze_student_readiness(
    student_id: uuid.UUID,
    role_name: str = "Software Developer",
    db: Session = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    # Fetch Student
    student = db.get(StudentProfile, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
        
    # Fetch Role (Mock if not exists, or create default)
    role_stmt = select(JobRole).where(JobRole.role_name == role_name)
    role = db.execute(role_stmt).scalars().first()
    
    if not role:
        # Create a mock role for MVP
        role = JobRole(role_name=role_name, required_skills="Python, SQL, React, Communication")
        db.add(role)
        db.commit()
        db.refresh(role)
        
    # Calculate Score
    score_data = calculate_readiness_score(student, role_name)
    
    # Gap Analysis
    gaps = identify_skill_gaps(student, role)
    
    # Recommendations
    recs = generate_recommendations(student, role_name, gaps)
    
    # detailed response without saving for now (or save if needed)
    return {
        "student_id": student_id,
        "role": role_name,
        "readiness_score": score_data,
        "gap_analysis": gaps,
        "recommendations": recs
    }
