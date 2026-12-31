from fastapi import Depends, APIRouter, HTTPException
from typing import Annotated
from src.models import User
from src.schemas import UserBase, Classified, UserResponse
from datetime import date
from src.database import get_db
from sqlalchemy import select, or_
from sqlalchemy.exc import IntegrityError
from src.dependencies import get_password_hash, get_current_user

router = APIRouter(prefix="/users")


@router.post("")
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
        hash_password=get_password_hash(pwd.password),
        private_act=False,
    )
    try:
        db.add(new_user)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=500, detail="database integrity issue")
    return {"message": "user added!"}


@router.get("/me")
def get_me(current: Annotated[User, Depends(get_current_user)]):
    response = UserResponse(
        name=current.name,
        username=current.username,
        email=current.email,
        phone_number=current.phone_number,
        latitude=current.latitude,
        longitude=current.latitude,
        account_bday=current.account_bday,
        user_bday=current.user_bday,
        private_act=current.private_act,
    )
    return response
