#in this module we will defind ethe table structure of our database

from app.core.database import base
from sqlalchemy import Integer , String , Column 


class Post(base):
    __tablename__='post'
    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    dept=Column(String,nullable=False)
    count=Column(Integer,nullable=False)




  