from app.models import User

from sqlalchemy.orm import Session



def create_user(db: Session, user: User) -> User:
    db.add(user)
    return user

def get_user_by_username(db: Session, username: str) -> User | None:
    return db.query(User).filter(User.username == username).first()

def get_user_by_email(db:Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()

def get_user_by_id(db:Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


