from decimal import Decimal
from sqlalchemy import ForeignKey,Numeric,String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
class Book(Base):
    __tablename__ = "books"

    id:Mapped[int] = mapped_column(primary_key=True)
    title:Mapped[str] = mapped_column(String(200))
    isbn: Mapped[str] = mapped_column(String(13), unique=True)
    published_year: Mapped[int | None]
    price: Mapped[Decimal] = mapped_column(Numeric(6,2))
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    author:Mapped["Author"] = relationship(back_populates="books")