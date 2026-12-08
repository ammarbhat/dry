from fastapi import FastAPI, Depends
from src.database import Base, engine, get_db
from src.models import User
from datetime import date
from src.routers import auth

Base.metadata.create_all(engine)

app = FastAPI()

app.include_router(auth.router)


@app.get("/")
def root():
    return {"message": "welcome to root"}


@app.post("/users")
def create_account(db=Depends(get_db)):
    db.add(
        User(
            name="ammar",
            username="ammar",
            email="hggjg",
            phone_number=9098709,
            password_hash="hiuhyouygjg",
            latitude=float(70.00),
            longitude=float(90.01),
            account_bday=date.today(),
            user_bday=date(2004, 10, 2),
        )
    )
    db.commit()
