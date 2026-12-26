from fastapi import Depends, HTTPException, status, APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from src.schemas import Token, RefreshRequest
from src.models import RefreshToken
from datetime import timedelta
from typing import Annotated
from src.database import get_db
from src.dependencies import (
    authenticate_user,
    create_access_token,
    create_refresh_token,
)
from src.config import settings
import jwt
from jwt.exceptions import PyJWTError
from sqlalchemy import select

router = APIRouter()
from src.models import User


@router.post("/token")
def login_for_acess_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db=Depends(get_db)
) -> Token:
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token({"sub": user.email})
    db.add(RefreshToken(token=refresh_token, user_id=user.id))
    db.commit()
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


@router.post("/token/refresh", response_model=Token)
def refresh_token(data: RefreshRequest, db=Depends(get_db)):
    try:
        payload = jwt.decode(
            data.refresh_token,
            settings.REFRESH_SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
        email = payload.get("sub")

    except PyJWTError:
        raise HTTPException(status_code=403, detail="Invalid refresh token")
    token_in_db = db.scalars(
        select(RefreshToken).where(RefreshToken.token == data.refresh_token)
    ).first()

    if not token_in_db:
        raise HTTPException(status_code=403, detail="Refresh token not found")
    user = db.scalars(select(User).where(User.email == email)).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_access_token = create_access_token({"sub": user.email})
    new_refresh_token = create_refresh_token({"sub": user.email})
    # Token rotation: delete old and insert new
    db.delete(token_in_db)
    db.add(RefreshToken(token=new_refresh_token, user_id=user.id))
    db.commit()

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
    }
