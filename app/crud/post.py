from sqlalchemy.orm import Session 
from app.models.post import Post
from app.schemas.design import PostCreate

def Create_book(db:Session , post:PostCreate):
    new_post = Post(
        name=post.name,
        dept=post.dept,
        count=post.count
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

def Get_book(db:Session , p_id:int):
    return db.query(Post).filter(Post.id==p_id).first()

def Update_info(db:Session , p_id:int, post:PostCreate):
    existing_book = db.query(Post).filter(Post.id == p_id).first()

    if not existing_book:
        return None
    
    existing_book.name = post.name
    existing_book.dept = post.dept
    existing_book.count = post.count

    db.commit()
    db.refresh(existing_book)
    return existing_book

def Delete_book(db:Session , p_id:int):
    d_book=db.query(Post).filter(Post.id==p_id).first()

    if not d_book:
        return None

    db.delete(d_book)
    db.commit()
    return d_book 


      
    


