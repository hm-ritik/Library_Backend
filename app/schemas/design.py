from pydantic import BaseModel , Field



class PostCreate(BaseModel):
    name: str
    dept: str
    count: int
class PostResponse(BaseModel):
    id: int
    name: str
    dept: str
    count: int

    class Config:
        from_attributes = True