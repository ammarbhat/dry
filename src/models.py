from src.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Float
from datetime import date
from typing import Optional


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    username: Mapped[str]
    email: Mapped[str]
    phone_number: Mapped[int]
    hash_password: Mapped[str]
    latitude: Mapped[Optional[float]]
    longitude: Mapped[Optional[float]]
    account_bday: Mapped[Optional[date]]
    user_bday: Mapped[date]
    account_type: Mapped[str]
