from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from typing import List
from app.database import get_db
from app.models import User
from app.schemas import UserRead
from app.auth import get_current_user, TokenData

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.get("/me", response_model=UserRead)
async def read_users_me(
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    statement = select(User).where(User.email == current_user.email)
    user = db.execute(statement).scalars().first()
    return user

@router.get("/", response_model=List[UserRead])
async def read_users(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    users = db.execute(select(User).offset(skip).limit(limit)).scalars().all()
    return users
