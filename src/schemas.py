from pydantic import BaseModel, EmailStr
from datetime import date


class User(BaseModel):
    name: str
    username: str
    email: EmailStr
    phone_number: int
    latitude: float
    longitude: float
    account_bday: date
    user_bday: date


class Classified(BaseModel):
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: int | None = None
