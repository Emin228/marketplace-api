


from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas import UserResponse, Ad 
from app.service import users as user_service
from app.dependency import get_db


router = APIRouter()


@router.get('/me', response_model=UserResponse)
def get_me(user_id: int, db: Session = Depends(get_db)) -> UserResponse:
    return user_service.get_me(db, user_id)


@router.patch('/me', response_model=UserResponse)
def edit_me():
    return 

@router.delete('/me')
def delete_me(user_id: int):
    return 

@router.get('/users/{user_id}')
def get_user_by_id(user_id: int):
    return 

@router.get('/users/{user_id}/ads') 
def get_users_ads(user_id: int) -> list[Ad]:
    return 