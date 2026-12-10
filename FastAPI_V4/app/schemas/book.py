from pydantic import BaseModel, ConfigDict, Field
class BookCreate(BaseModel):
    title:str = Field(min_length=1, max_length=200)
    isbn: str = Field(default=None, min_length=10, max_length=13)
    published_year: int | None = None
    price: float = Field(ge=0)
    author_id: int
class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    isbn: str | None = Field(default=None, min_length=10, max_length=13)
    published_year: int | None = None
    price: float | None = Field(default=None,ge=0)
    author_id: int | None = None
class BookOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:int
    title:str
    isbn:str
    published_year: int | None = None
    price: float
    author_id: int
class BookDetail(BaseModel):
    id:int
    title:str
    price:float
    author_name: str