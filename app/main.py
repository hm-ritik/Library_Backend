from fastapi import FastAPI
from app.models.post import Post
from app.core.database import base
from app.core.database import engine

app=FastAPI()

@app.get("/")
def health():
    return{
        "Message":"Checking Apis Working"
    }

base.metadata.create_all(bind=engine)

