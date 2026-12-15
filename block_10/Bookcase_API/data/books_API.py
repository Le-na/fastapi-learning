from fastapi import FastAPI, HTTPException
from typing import Annotated
import os

from pydantic import BaseModel, Field
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session



engine = create_engine(os.getenv("DATABASE_URL", "postgresql+psycopg2://elena:fastapi123@localhost/bookcase_db"))


class Base(DeclarativeBase):
    pass

class Bookcase(Base):
    __tablename__ = "book"
    id: Mapped[int] = mapped_column(primary_key= True)
    author: Mapped[str]
    title: Mapped[str]
    price: Mapped[int]
    promo: Mapped[str | None]


Base.metadata.create_all(engine)
print("Таблица book создана в bookcase_db.db")

# список всех книг
def all_books():
    with Session(engine) as session:
        books = session.scalars(select(Bookcase)).all()
        return [{"id": b.id, "author": b.author, "title": b.title, "price": b.price
                 } for b in books]


# поиск по id
def one_book(book_id: int):
    with Session(engine) as session:
        book = session.scalars(select(Bookcase).where(Bookcase.id == book_id)).first()
        if book is None:
            raise HTTPException (status_code=404, detail="Такой книги не существует")
        return {"id": book.id, "author": book.author,
                "title": book.title, "price": book.price}


# поиск по слову
def search_book(word: str):
    with Session(engine) as session:
        # book = session.scalars(select(Bookcase).where(Bookcase.title == word)).all()
        # contains = содержит. Подстрока внутри строки
        book = session.scalars(select(Bookcase).where(Bookcase.title.contains(word))).all()
        if book is None:
            raise HTTPException (status_code=404, detail="Такой книги не существует")
        return [{"id": b.id, "author": b.author, "title": b.title, "price": b.price} for b in book]


class BookIN(BaseModel):
    author: Annotated[str, Field(min_length=2)]
    title: Annotated[str, Field(min_length=2)]
    price: int
    promo: Annotated[str, Field(pattern="^secret123$")] = None
"""
без этих якорей ^$ вот этот код "secret123" будет сравниваться не как ==, а как in 
так что проверку смогут пройти "mysecret123" или "secret112" 
"""

class BookOUT(BaseModel):
    id: int
    author: str
    title: str
    price: int



# добавление данных в БД
def create_book(body: BookIN):
    with Session(engine) as session:
        book = Bookcase(author = body.author, title=body.title, price=body.price, promo=body.promo)
        session.add(book)
        session.commit()
        session.refresh(book)
        return {"id": book.id, "author": book.author, "title": book.title, "price": book.price}



# изменение
def update_book(book_id: int, body: BookIN):
    with Session(engine) as session:
        book = session.scalars(select(Bookcase).where(Bookcase.id == book_id)).first()
        if book is None:
            raise HTTPException (status_code=404, detail="Такой книги нет")
        book.author = body.author
        book.title = body.title
        book.promo = body.promo
        book.price = body.price
        session.commit()
        session.refresh(book)
        return {"id": book_id, "author": book.author, "title": book.title, "price": book.price}



# удаление
def delete_book(book_id: int):
    with Session(engine) as session:
        book = session.scalars(select(Bookcase).where(Bookcase.id == book_id)).first()
        if book is None:
            raise HTTPException (status_code=404, detail="Такой книги нет")
        # print(f"Удаленная книга", [book_id, book.author, book.title, book.price])
        session.delete(book)
        session.commit()
