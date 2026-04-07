from pydantic import BaseModel , Field



class PostCreate():
    id=int
    name=str

class PostResponse():
    id=int
    name=str
    dept=str
    count=int

    class config():
        orm_mode=True