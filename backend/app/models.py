from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List, Dict
from enum import Enum
import uuid
from datetime import datetime
from sqlalchemy import Column, JSON

# Enums
class UserRole(str, Enum):
    student = "student"
    faculty = "faculty"
    hod = "hod"
    placement_officer = "placement_officer"
    admin = "admin"

class SkillLevel(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"
    expert = "expert"

# User Model
class User(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    full_name: Optional[str] = None
    role: UserRole = Field(default=UserRole.student)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    student_profile: Optional["StudentProfile"] = Relationship(back_populates="user")

# Student Profile
class StudentProfile(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    batch: str # e.g., 2022-2026
    department: str # e.g., CSE, ECE
    section: Optional[str] = None
    enrollment_number: str = Field(unique=True)
    github_url: Optional[str] = None
    leetcode_url: Optional[str] = None
    resume_link: Optional[str] = None
    
    user: User = Relationship(back_populates="student_profile")
    academic_record: Optional["AcademicRecord"] = Relationship(back_populates="student")
    technical_skills: List["TechnicalSkill"] = Relationship(back_populates="student")
    soft_skills: Optional["SoftSkill"] = Relationship(back_populates="student")
    projects: List["Project"] = Relationship(back_populates="student")
    readiness_scores: List["ReadinessScore"] = Relationship(back_populates="student")

# Academic Data
class AcademicRecord(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    student_id: uuid.UUID = Field(foreign_key="studentprofile.id")
    cgpa: float
    tenth_marks: float
    twelfth_marks: float
    backlogs: int = Field(default=0)
    
    student: StudentProfile = Relationship(back_populates="academic_record")

# Technical Skills
class TechnicalSkill(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    student_id: uuid.UUID = Field(foreign_key="studentprofile.id")
    skill_name: str # e.g., Python, React
    proficiency_level: SkillLevel
    test_score: Optional[float] = None # Internal or external test score (0-100)
    
    student: StudentProfile = Relationship(back_populates="technical_skills")

# Soft Skills
class SoftSkill(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    student_id: uuid.UUID = Field(foreign_key="studentprofile.id")
    communication_score: float # 0-100
    confidence_score: float # 0-100
    interview_readiness_score: float # 0-100
    
    student: StudentProfile = Relationship(back_populates="soft_skills")

# Projects
class Project(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    student_id: uuid.UUID = Field(foreign_key="studentprofile.id")
    title: str
    description: str
    tech_stack: str # Comma separated
    github_link: Optional[str] = None
    
    student: StudentProfile = Relationship(back_populates="projects")

# Readiness & Roles
class JobRole(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    role_name: str # e.g., "Full Stack Developer"
    required_skills: str # JSON or comma separated keywords, simplified for MVP
    
    scores: List["ReadinessScore"] = Relationship(back_populates="job_role")

class ReadinessScore(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    student_id: uuid.UUID = Field(foreign_key="studentprofile.id")
    role_id: uuid.UUID = Field(foreign_key="jobrole.id")
    score: float # 0-100
    confidence_band: str # Low, Moderate, High
    calculated_at: datetime = Field(default_factory=datetime.utcnow)
    
    student: StudentProfile = Relationship(back_populates="readiness_scores")
    job_role: JobRole = Relationship(back_populates="scores")
    recommendations: List["Recommendation"] = Relationship(back_populates="readiness_score")

class Recommendation(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    readiness_score_id: uuid.UUID = Field(foreign_key="readinessscore.id")
    period: str # "30_days", "60_days"
    content: dict = Field(default={}, sa_column=Column(JSON)) # JSON field for structured plan
    
    readiness_score: ReadinessScore = Relationship(back_populates="recommendations")

class Token(SQLModel):
    access_token: str
    token_type: str

class TokenData(SQLModel):
    email: Optional[str] = None
