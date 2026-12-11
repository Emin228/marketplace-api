from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from app.schemas import UserCreate
from app.dependency import get_db

from app.service import users as user_service


router = APIRouter()


@router.post('/create_user')
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return user_service.create_user(db, user)