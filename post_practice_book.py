from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Book(BaseModel):
    book_name: str
    author: str
    pub_year: int


@app.post("/books")
async def post_book(book: Book):
    return book


prim = Book(book_name="IT_course", author="Boris", pub_year=2028)
print(prim)