from sqlalchemy.orm import session 
from app.models.post import Post
from app.schemas.design import PostCreate

def Create_book(db:session  , post:PostCreate ):
    new_post=Post(
       id=post.id,
       name=post.name
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

def Get_book(db:session , p_id:int):
    return db.query(Post).filter(Post.id==p_id).first()

def Update_info(db:session , p_id=int, post=PostCreate):
    exixting_book=db.query(Post).filter(post.id==p_id).first()

    if  not exixting_book:
        return None
    
    exixting_book.id=post.id
    exixting_book.name=post.name

    db.commit()
    db.refresh(exixting_book)
    return exixting_book

def Delete_book(db:session , p_id:int):
    d_book=db.query(Post).filter(Post.id==p_id).first()

    if not d_book:
        return None

    db.delete(d_book)
    db.commit()
    return d_book 


      
    


