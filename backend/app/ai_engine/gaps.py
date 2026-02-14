from app.models import StudentProfile, JobRole

def identify_skill_gaps(student: StudentProfile, role: JobRole) -> dict:
    # Mock role skills for MVP if role.required_skills is string
    # In real app, parse role.required_skills
    
    # Assuming role.required_skills is a comma-sep string "Python,React,SQL"
    required_skills = [s.strip().lower() for s in role.required_skills.split(",")]
    
    student_skills = {
        s.skill_name.lower(): s.proficiency_level 
        for s in student.technical_skills
    }
    
    missing_skills = []
    weak_skills = []
    
    proficiency_order = ["beginner", "intermediate", "advanced", "expert"]
    
    for req_skill in required_skills:
        if req_skill not in student_skills:
            missing_skills.append(req_skill)
        else:
            # Check proficiency (Assuming 'intermediate' is baseline requirement)
            current_level = student_skills[req_skill]
            if proficiency_order.index(current_level) < 1: # Beginner is weak
                weak_skills.append(req_skill)
                
    return {
        "missing_skills": missing_skills,
        "weak_skills": weak_skills,
        "total_missing": len(missing_skills),
        "total_weak": len(weak_skills)
    }
