from fastapi import APIRouter  , Depends , HTTPException
from app.core.database import SessionLocal
from sqlalchemy.orm import Session
from app.schemas.design import PostCreate , PostResponse
from app.crud.post import Create_book , Update_info , Get_book ,  Delete_book

def getdb():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()    

router=APIRouter(prefix="/post" , tags=["Post"])

@router.get("/",response_model=PostResponse)
def get_book(book_id:int , db:Session=Depends(getdb)):
    book1= Get_book(db, book_id)
    if not book1:
        raise HTTPException(status_code=404 , detail="Book Not Found")
    return book1


@router.post("/", response_model=PostResponse)
def create_book(post: PostCreate, db: Session = Depends(getdb)):
    return Create_book(db, post)


@router.put("/", response_model=PostResponse)
def update_book(book_id: int, post: PostCreate, db: Session = Depends(getdb)):
    book = Update_info(db, book_id, post)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.delete("/{book_id}")
def delete_book(book_id:int , db:Session=Depends(getdb)):
    book=Delete_book(db,book_id)
    if not book:
        raise HTTPException(status_code=404 , detail="Book not Found")
    return {
        "message":"book is deleted"
    }