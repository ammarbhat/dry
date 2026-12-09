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
    account_type: Literal["customer", "restaurant", "indv_chef", "vector"] = "customer"


class Classified(BaseModel):
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: int | None = None
