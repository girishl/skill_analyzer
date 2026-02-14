from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import create_db_and_tables
from app.routers import auth, users, students, analysis

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    create_db_and_tables()
    print("Starting up AI Placement Intelligence Engine...")
    yield
    # Shutdown logic
    print("Shutting down...")

app = FastAPI(
    title="AI Placement Intelligence & Recommendation Engine",
    description="Backend API for Skill Gap Analysis and Placement Readiness",
    version="1.0.0",
    lifespan=lifespan
)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(students.router)
app.include_router(analysis.router)

@app.get("/")
async def root():
    return {"message": "Welcome to AI Placement Intelligence API"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}

