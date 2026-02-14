@echo off
echo Starting AI Placement Intelligence Platform (Local Mode)...

REM Start Backend
start cmd /k "cd backend && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && set DATABASE_URL=sqlite:///./skill_analyzer.db && uvicorn main:app --reload"

REM Start Frontend
start cmd /k "cd frontend && npm install && npm run dev"

echo Services starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
pause
