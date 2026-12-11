
from app.schemas import UserCreate



from sqlalchemy.orm import Session


def create_user(db: Session, user: UserCreate):
    return 