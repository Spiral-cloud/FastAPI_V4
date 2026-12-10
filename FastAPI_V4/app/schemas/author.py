from pydantic import BaseModel, ConfigDict, Field
class AuthorCreate(BaseModel):
    name:str = Field(min_length=1, max_length=100)
    country: str | None = None
class AuthorOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:int
    name:str
    country: str | None = None

