from fastapi import FastAPI, HTTPException
from typing import Annotated
import os

from pydantic import BaseModel, Field
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


app = FastAPI()

engine = create_engine(os.getenv("DATABASE_URL", "postgresql+psycopg2://elena:fastapi123@localhost/bookcase_db"))


class Base(DeclarativeBase):
    pass

class Reviews(Base):
    __tablename__ = "reviews"
    id: Mapped[int] = mapped_column(primary_key=True)
    reader: Mapped[str]
    text: Mapped[str]
    rating: Mapped[int]
    promo: Mapped[str | None]


Base.metadata.create_all(engine)
print("Таблица reviews создана в bookcase_db.db")



# список всех отзывов
def all_reviews():
    with Session(engine) as session:
        review = session.scalars(select(Reviews)).all()
        return [{"id": b.id, "reader": b.reader, "text": b.text,
                 "rating": b.rating} for b in review]



class ReviewIN(BaseModel):
    reader: Annotated[str, Field(min_length=2)]
    text: Annotated[str, Field(min_length=10)]
    rating: Annotated[int, Field(ge=1, le=5)]  # числа от 1 до 5
    promo: Annotated[str, Field(pattern="secret123")] = None


class ReviewOUT(BaseModel):
    id: int
    reader: str
    text: str
    rating: int



# добавление данных в БД
def create_review(body: ReviewIN):
    with Session(engine) as session:
        review = Reviews(reader = body.reader, text=body.text, rating=body.rating,
                         promo=body.promo)
        session.add(review)
        session.commit()
        session.refresh(review)
        return {"id": review.id, "reader": review.reader,
                "text": review.text, "rating": review.rating}


# изменение
def update_review(review_id: int, body: ReviewIN):
    with Session(engine) as session:
        review = session.scalars(select(Reviews).where(Reviews.id == review_id)).first()
        if review is None:
            raise HTTPException (status_code=404, detail="Такого отзыва нет")
        review.reader = body.reader
        review.text = body.text
        review.rating = body.rating
        review.promo = body.promo
        session.commit()
        session.refresh(review)
        return {"id": review.id, "reader": review.reader,
                "text": review.text, "rating": review.rating}



# удаление
def delete_review(review_id: int):
    with Session(engine) as session:
        review = session.scalars(select(Reviews).where(Reviews.id == review_id)).first()
        if review is None:
            raise HTTPException (status_code=404, detail="Такого отзыва нет")
        session.delete(review)
        session.commit()
