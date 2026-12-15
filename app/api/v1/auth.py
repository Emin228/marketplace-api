from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from app.schemas import UserCreate, UserResponse
from app.dependency import get_db

from app.service import users as user_service


router = APIRouter()


@router.post('/register', response_model=UserResponse, status_code=201)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    return user_service.register_user(db, user)

@router.post('/login')
def login_user():
    return 

@router.post('/refresh')
def refresh_user():
    return 

@router.post('/logout')
def logout_user():
    return
