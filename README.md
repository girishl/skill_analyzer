# AI Placement Intelligence & Recommendation Engine

## Overview
A production-ready SaaS platform for Engineering Colleges to analyze student skills, identify gaps, and predict placement readiness using AI.

## Architecture
- **Frontend**: Next.js 14 (App Router), Tailwind CSS, TypeScript
- **Backend**: FastAPI, SQLModel (PostgreSQL), Python 3.11
- **Database**: PostgreSQL
- **AI Engine**: Custom weighted scoring & rule-based recommendation engine (Scikit-Learn stub included)
- **Infrastructure**: Docker Compose

## Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local dev)
- Python 3.10+ (for local dev)

## Setup & Running

### 1. Run with Docker (Recommended)
This will start the Database, Backend, and Frontend.
```bash
docker-compose up --build
```
- **Frontend**: [http://localhost:3000](http://localhost:3000)
- **Backend API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

### 2. Manual Setup (Local Dev)

#### Backend
```bash
cd backend
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Features Implemented
- **User Authentication**: JWT-based login/register (Student role supported).
- **Student Profile**: Manage academic records, technical skills, projects.
- **AI Readiness Analysis**: 
  - Calculates role-specific readiness score (0-100%).
  - Identifies missing and weak skills.
  - Generates a 30-day improvement plan.
- **Dashboard**: Visual readiness overview.

## API Endpoints (Key)
- `POST /auth/register`: Create account
- `POST /students/profile`: specific to student role
- `POST /analysis/readiness/{student_id}`: Trigger AI analysis

## Folder Structure
- `/backend`: FastAPI service
- `/frontend`: Next.js service
- `/docker`: Docker config
