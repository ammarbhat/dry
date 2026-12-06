from fastapi import  FastAPI
from src.database import Base, engine, get_db

Base.metadata.create_all(engine)

app  = FastAPI()



@app.get('/')
def root():
    return{"message" : "welcome to root"}

#@app.post('/users')
#def create_account()