from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from app.schemas import UserCreate, UserResponse
from app.dependency import get_db

from app.service import users as user_service


router = APIRouter()


@router.post('/register', response_model=UserResponse, status_code=201)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    return user_service.register_user(db, user)

@router.get('/me', response_model=UserResponse)
def get_me(user_id: int, db: Session = Depends(get_db)) -> UserResponse:
    return user_service.get_me(db, user_id)


@router.patch('/me', response_model=UserResponse)


