
from fastapi import HTTPException

from app.models import User
from app.schemas import UserCreate
from app.repository import users as users_repository
from app.core import security

from sqlalchemy.orm import Session


def register_user(db: Session, user: UserCreate) -> User:
    if users_repository.get_user_by_username(db, user.username):
        raise HTTPException(
            status_code=409,
            detail="Username already exist"
        )

    if users_repository.get_user_by_email(db, user.email):
        raise HTTPException(
            status_code=409,
            detail=f"User with email {user.email} already exist"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=security.hash_password(user.password)
    )
    created_user = users_repository.create_user(db, new_user)
    db.commit()
    db.refresh(created_user)
    return created_user


def get_user_by_id(db: Session, user_id: int):
    user = users_repository.get_user_by_id(db, user_id)


    if user is None:
        raise HTTPException(
            status_code=404,
            detail=f'User with id {user_id} does not exist'
        )

    return user