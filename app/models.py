from decimal import Decimal

from app.database import Base

from sqlalchemy.orm import Mapped, mapped_column

class Ad(Base):
    __tablename__ = 'ads'

    id: Mapped[int] = mapped_column(primary_key=True)
    ad_name: Mapped[str]
    description: Mapped[str | None]
    price: Mapped[Decimal]
