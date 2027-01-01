from fastapi.testclient import TestClient
import pytest
from src.main import app
from src.dependencies import get_current_user
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from src.database import Base, get_db
from src.models import User
from datetime import date
from sqlalchemy.pool import StaticPool
from pwdlib import PasswordHash
from fastapi import Depends

password_hash = PasswordHash.recommended()

client = TestClient(app)
engine = create_engine("postgresql://postgres:aa@localhost:5432/postgres")
Base.metadata.create_all(bind=engine)
TestingSession = sessionmaker(bind=engine)


@pytest.fixture
def test_db():
    db = TestingSession()
    yield db
    db.close()


@pytest.fixture(autouse=True)
def seed_test_user(setup_and_teardown_db):
    db = TestingSession()
    user = User(
        name="amm",
        username="testusr",
        email="test@test.com",
        hash_password=password_hash.hash("string"),
        account_bday=date.today(),
        phone_number=00,
        latitude=0,
        longitude=0,
        user_bday="12-12-2012",
        private_act=True,
    )
    db.add(user)
    db.commit()
    db.close()


@pytest.fixture(autouse=True)
def setup_and_teardown_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user(db=Depends(get_db)):
    return db.query(User).filter(User.id == 1).first()


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_get_me():
    response = client.get("/users/me")
    assert response.status_code == 200
    assert response.json()["username"] == "testusr"
