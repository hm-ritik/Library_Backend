from fastapi import FastAPI
from app.models.post import Post
from app.core.database import base
from app.core.database import engine
from app.api.routes import routes as rt


app=FastAPI()
app.include_router(rt.router)
@app.get("/")
def health():
    return{
        "Message":"Checking Apis Working"
    }

base.metadata.create_all(bind=engine)

