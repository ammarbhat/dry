from src.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Float, UniqueConstraint, DateTime
from datetime import date, datetime, timedelta, timezone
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
    private_act: Mapped[bool]


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(primary_key=True)
    token: Mapped[str] = mapped_column(unique=True)
    user_id: Mapped[int]
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc) + timedelta(days=7),
    )
