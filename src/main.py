from fastapi import FastAPI, Depends
from src.database import Base, engine, get_db
from src.models import User
from datetime import date
from src.routers import auth, user
from typing import Annotated

Base.metadata.create_all(engine)
from src.dependencies import get_current_user

app = FastAPI()

app.include_router(auth.router)
app.include_router(user.router)


@app.get("/")
def root(
    current: Annotated[User, Depends(get_current_user)],
):
    return {"message": "welcome to root"}
