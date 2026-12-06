from src.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Float
from datetime import date
class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] 
    usename: Mapped[str]
    email: Mapped[str]
    phone_number: Mapped[str]
    password_hash: Mapped[str]
    latitude: Mapped[Float]
    longitude: Mapped[Float]
    account_bday: Mapped[date]
    user_bday: Mapped[date]