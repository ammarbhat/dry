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
    refresh_token: str
    token_type: str


class RefreshRequest(BaseModel):
    refresh_token: str


class UserResponse(BaseModel):
    name: str
    username: str
    email: EmailStr
    phone_number: int
    account_bday: date
    user_bday: date
    private_act: bool
    latitude: float
    longitude: float
