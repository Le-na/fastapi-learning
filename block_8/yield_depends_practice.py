"""
yield отдаёт «Братьев Гримм» не прямо в return,
а в ПАРАМЕТР моего эндпоинта (book)
"""

from fastapi import FastAPI, Depends
from typing import Annotated


app = FastAPI()

# 1 зависимость yield
def open_door():
    print("1. ДО yield: дверь открыта, гость впущен")
    yield "гость"
    print("3. ПОСЛЕ yield: дверь закрыта, уборка после ответа")

@app.get("/table")
async def get_table(guest: Annotated[str, Depends(open_door)]):
    print("2. ВНУТРИ эндпоинта: гость за столиком")
    return {"message": f"Добро пожаловать, {guest}!"}



# 2 зависимость yield
def open_book():
    print("Открыли книгу")
    yield "Братьев Гримм"
    print("Закрыли книгу")

@app.get("/book")
async def get_book(book: Annotated[str, Depends(open_book)]):
    print("Читаем книгу")
    return {"message": f"Выбрали книгу {book}"}



