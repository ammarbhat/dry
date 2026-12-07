from src.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Float
from datetime import date


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    username: Mapped[str]
    email: Mapped[str]
    phone_number: Mapped[int]
    password_hash: Mapped[str]
    latitude: Mapped[float]
    longitude: Mapped[float]
    account_bday: Mapped[date]
    user_bday: Mapped[date]
