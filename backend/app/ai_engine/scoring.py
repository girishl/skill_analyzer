from app.models import StudentProfile, UserRole

# Configurable Weights (could be moved to DB/Config)
WEIGHTS = {
    "technical": 0.4,
    "academic": 0.2,
    "soft_skill": 0.2,
    "projects": 0.15,
    "engagement": 0.05
}

def calculate_technical_score(student: StudentProfile) -> float:
    if not student.technical_skills:
        return 0.0
    
    total_score = 0
    # Simple logic: Average of test scores or mapped proficiency
    # Proficiency mapping: beginner=25, intermediate=50, advanced=75, expert=100
    proficiency_map = {
        "beginner": 25, 
        "intermediate": 50, 
        "advanced": 75, 
        "expert": 100
    }
    
    valid_skills = 0
    for skill in student.technical_skills:
        score = skill.test_score if skill.test_score is not None else proficiency_map.get(skill.proficiency_level, 0)
        total_score += score
        valid_skills += 1
        
    return total_score / valid_skills if valid_skills > 0 else 0.0

def calculate_academic_score(student: StudentProfile) -> float:
    if not student.academic_record:
        return 0.0
    # Normalize CGPA (assuming Scale of 10) to 100
    return (student.academic_record.cgpa * 10)

def calculate_soft_skill_score(student: StudentProfile) -> float:
    if not student.soft_skills:
        return 0.0
    # Average of components
    ss = student.soft_skills
    return (ss.communication_score + ss.confidence_score + ss.interview_readiness_score) / 3

def calculate_project_score(student: StudentProfile) -> float:
    # Based on count and description length (mock logic)
    if not student.projects:
        return 0.0
    
    score = min(len(student.projects) * 20, 100) # 5 projects = 100
    return float(score)

def calculate_engagement_score(student: StudentProfile) -> float:
    # Placeholder: Random or high default for now as we don't have engagement data module yet
    return 80.0

def calculate_readiness_score(student: StudentProfile, role_name: str = "General") -> dict:
    tech_score = calculate_technical_score(student)
    acad_score = calculate_academic_score(student)
    soft_score = calculate_soft_skill_score(student)
    proj_score = calculate_project_score(student)
    eng_score = calculate_engagement_score(student)
    
    # Adjust weights based on role if needed (future extension)
    
    final_score = (
        tech_score * WEIGHTS["technical"] +
        acad_score * WEIGHTS["academic"] +
        soft_score * WEIGHTS["soft_skill"] +
        proj_score * WEIGHTS["projects"] +
        eng_score * WEIGHTS["engagement"]
    )
    
    confidence_band = "Low"
    if final_score > 70:
        confidence_band = "High"
    elif final_score > 40:
        confidence_band = "Moderate"
        
    return {
        "score": round(final_score, 2),
        "confidence_band": confidence_band,
        "details": {
            "technical": tech_score,
            "academic": acad_score,
            "soft_skill": soft_score,
            "projects": proj_score,
            "engagement": eng_score
        }
    }
