from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Author
from app.schemas.author import AuthorCreate
def get_authors(db: Session):
    return db.scalars(select(Author).order_by(Author.id)).all()
def get_author(db:Session, author_id:int):
    return db.get(Author, author_id)
def create_author(db: Session, data: AuthorCreate):
    author = Author(**data.model_dump())
    db.add(author)
    db.commit()
    db.refresh(author)
    return author
def delete_author(db:Session, author: Author):
    db.delete(author)
    db.commit()
