from fastapi import Depends, APIRouter
from typing import Annotated
from src.models import User
from datetime import date
from src.database import get_db

router = APIRouter()


@router.post("/users")
def create_account(db=Depends(get_db)):
    db.add(
        User(
            name="ammar",
            username="ammar",
            email="hggjg",
            phone_number=9098709,
            hash_password="hiuhyouygjg",
            latitude=float(70.00),
            longitude=float(90.01),
            account_bday=date.today(),
            user_bday=date(2004, 10, 2),
        )
    )
    db.commit()
