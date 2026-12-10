from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models import Author, Book
from app.schemas.book import BookCreate

def get_books(db:Session, author_id:int|None = None, max_price: float | None = None, search: str | None = None):
    stmt = select(Book)
    if author_id is not None:
        stmt = stmt.where(Book.author_id == author_id)
    if max_price is not None:
        stmt = stmt.where(Book.price <= max_price)
    if search:
        stmt = stmt.where(Book.title.contains(search))
    return db.scalars(stmt.order_by(Book.id)).all()
def get_book_details(db:Session):
    stmt = (select(Book.id, Book.title,Book.price,Author.name.label("author_name")).join(Author, Book.author_id == Author.id).order_by(Book.id))
    return db.execute(stmt).mappings().all()
def get_book(db:Session, book_id: int):
    return db.get(Book, book_id)
def create_book(db:Session, data:BookCreate):
    book = Book(**data.model_dump())
    db.add(book)
    try:
        db.commit
    except IntegrityError:
        db.rollback()
    db.refresh(book)
    return book
def update_book(db:Session, book, changes: dict):
    for key, value in changes.items():
        setattr(book, key, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(book)
    return book
def delete_book(db:Session, book: Book):
    db.delete(book)
    db.commit()