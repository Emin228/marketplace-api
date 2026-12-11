from decimal import Decimal

from app.database import Base

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, String
from datetime import datetime, timezone

class Ad(Base):
    __tablename__ = 'ads'

    id: Mapped[int] = mapped_column(primary_key=True)
    ad_name: Mapped[str]
    description: Mapped[str | None]
    price: Mapped[Decimal]

class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50),unique=True, nullable=False, )
    email: Mapped[str] = mapped_column(String(254),unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255),nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at = Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
