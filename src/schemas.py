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
    password_hash: str
