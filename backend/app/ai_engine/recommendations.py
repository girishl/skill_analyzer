from app.models import StudentProfile
from .gaps import identify_skill_gaps

def generate_recommendations(student: StudentProfile, role_name: str, gaps: dict) -> dict:
    recommendations = []
    
    # Rule-based recommendations
    for skill in gaps["missing_skills"]:
        recommendations.append(f"Learn {skill.title()}: Complete a beginner course on Udemy/Coursera.")
        
    for skill in gaps["weak_skills"]:
        recommendations.append(f"Practice {skill.title()}: Build a mini-project to reach Intermediate level.")
        
    if not gaps["missing_skills"] and not gaps["weak_skills"]:
        recommendations.append("You are doing great! Focus on Advanced System Design and Mock Interviews.")
        
    # Generate 30-day plan
    plan_30_days = {
        "week_1": "Focus on " + (gaps["missing_skills"][0] if gaps["missing_skills"] else "Revision"),
        "week_2": "Build a small project using " + (gaps["missing_skills"][0] if gaps["missing_skills"] else "your core stack"),
        "week_3": "Mock Interviews and Soft Skill practice",
        "week_4": "Final Assessment and Resume Polish"
    }
    
    return {
        "action_items": recommendations,
        "plan_30_days": plan_30_days,
        "predicted_improvement": "15-20% boost in readiness score"
    }
