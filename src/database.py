from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from src.config import settings

engine = create_engine(settings.DATABASE_URL, echo=True)


class Base(DeclarativeBase):
    pass


Session = sessionmaker(autocommit=False, bind=engine, autoflush=False)


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
