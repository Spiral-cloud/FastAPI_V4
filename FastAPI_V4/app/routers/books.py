from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.crud import author as crud_author
from app.crud import book as crud_book
from app.database import get_db
from app.schemas.book import BookCreate, BookDetail, BookOut, BookUpdate
router = APIRouter(prefix="/books", tags=["Books"])
@router.get("", response_model=list[BookOut])
def get_books(author_id: int | None =None, max_price: float | None = Query(default=None, ge=0), search:str | None = None, db:Session = Depends(get_db),):
    return crud_book.get_books(db,author_id,max_price,search)
@router.get("/{book_id}", response_model=BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud_book.get_book(db,book_id)
    if book is None:
        raise HTTPException(status_code=404,detail="Book not found")
    return book
@router.post("", response_model=BookOut, status_code=201)
def create_book(new_book: BookCreate, db: Session = Depends(get_db)):
    if crud_author.get_author(db, new_book.author_id) is None:
        raise HTTPException(status_code=400, detail="author_id does not exist")
    try:
        return crud_book.create_book(db,new_book)
    except IntegrityError:
        raise HTTPException(status_code=409, detail="A book with this ISBN already exists")
@router.put("/{book_id}", response_model=BookOut)
def update_book(book_id: int , updated: BookCreate, db:Session = Depends(get_db)):
    book = crud_book.get_book(db, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    if crud_author.get_author(db,updated.author_id) is None:
        raise HTTPException(status_code=400, detail="author_id does not exist")
    try:
        return crud_book.update_book(db, book, updated.model_dump())
    except IntegrityError:
        raise HTTPException(status_code=409, detail= "A book with this ISBN already exists")
@router.patch("/{book_id}", response_model=BookOut)
def patch_book(book_id: int, partial:BookUpdate, db:Session = Depends(get_db)):
    book = crud_book.get_book(db, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    try:
        return crud_book.update_book(db,book,partial.model_dump(exclude_unset=True))
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Update breaks a database constraint")
@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = crud_book.get_book(db, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    crud_book.delete_book(db,book)