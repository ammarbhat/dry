from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Literal


class UserBase(BaseModel):
    name: str
    username: str
    email: EmailStr
    phone_number: int
    latitude: float
    longitude: float
    user_bday: date


class Classified(BaseModel):
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: int | None = None
