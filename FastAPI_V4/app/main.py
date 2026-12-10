from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database import get_db
from app.routers import books
app = FastAPI(title="Bookstore API", version="2.0.0")
app.include_router(books.router)
@app.get("/", tags=["Health"])
def root():
    return {"message": "Bookstore API is running"}
@app.get("/db-check", tags=["Health"])
def db_check(db:Session = Depends(get_db)):
    version = db.execute(text("SELECT VERSION()")).scalar()
    return {"database": "connected", "mysql_version":version}
