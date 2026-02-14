from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict
from app.models import UserRole, SkillLevel
import uuid
from datetime import datetime

# User Schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None
    role: UserRole = UserRole.student

class UserRead(BaseModel):
    id: uuid.UUID
    email: EmailStr
    full_name: Optional[str] = None
    role: UserRole
    is_active: bool

class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Technical Skill Schemas
class TechnicalSkillCreate(BaseModel):
    skill_name: str
    proficiency_level: SkillLevel
    test_score: Optional[float] = None

class TechnicalSkillRead(TechnicalSkillCreate):
    id: uuid.UUID
    student_id: uuid.UUID

# Soft Skill Schemas
class SoftSkillCreate(BaseModel):
    communication_score: float
    confidence_score: float
    interview_readiness_score: float

class SoftSkillRead(SoftSkillCreate):
    id: uuid.UUID
    student_id: uuid.UUID

# Academic Record Schemas
class AcademicRecordCreate(BaseModel):
    cgpa: float
    tenth_marks: float
    twelfth_marks: float
    backlogs: int = 0

class AcademicRecordRead(AcademicRecordCreate):
    id: uuid.UUID
    student_id: uuid.UUID

# Project Schemas
class ProjectCreate(BaseModel):
    title: str
    description: str
    tech_stack: str
    github_link: Optional[str] = None

class ProjectRead(ProjectCreate):
    id: uuid.UUID
    student_id: uuid.UUID

# Student Profile Schemas
class StudentProfileCreate(BaseModel):
    batch: str
    department: str
    section: Optional[str] = None
    enrollment_number: str
    github_url: Optional[str] = None
    leetcode_url: Optional[str] = None
    resume_link: Optional[str] = None

class StudentProfileRead(StudentProfileCreate):
    id: uuid.UUID
    user_id: uuid.UUID
    academic_record: Optional[AcademicRecordRead] = None
    technical_skills: List[TechnicalSkillRead] = []
    soft_skills: Optional[SoftSkillRead] = None
    projects: List[ProjectRead] = []

# Readiness Schemas (Simplified for now)
class ReadinessScoreRead(BaseModel):
    role_name: str
    score: float
    confidence_band: str
    calculated_at: datetime
