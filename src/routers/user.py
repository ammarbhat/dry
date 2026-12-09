from fastapi import Depends, APIRouter, HTTPException
from typing import Annotated
from src.models import User
from src.schemas import UserBase, Classified
from datetime import date
from src.database import get_db
from sqlalchemy import select, or_
from sqlalchemy.exc import IntegrityError
from src.dependencies import get_password_hash

router = APIRouter()


@router.post("/users")
def create_account(user: UserBase, pwd: Classified, db=Depends(get_db)):
    check = db.scalars(
        select(User).where(
            or_(User.username == user.username, User.email == user.email)
        )
    ).first()
    if check:
        if check.username == user.username:
            raise HTTPException(status_code=409, detail="username taken")
        elif check.email == user.email:
            raise HTTPException(status_code=409, detail="email already in use")
    new_user = User(
        name=user.name,
        username=user.name,
        email=user.email,
        phone_number=user.phone_number,
        latitude=user.latitude,
        longitude=user.longitude,
        account_bday=date.today(),
        user_bday=user.user_bday,
        account_type=user.account_type,
        hash_password=get_password_hash(pwd.password),
    )
    try:
        db.add(new_user)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=500, detail="database integrity issue")
    return {"message": "user added!"}
