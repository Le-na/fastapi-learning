from fastapi import FastAPI,  HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
import os


app = FastAPI()

# пароли в коде присутствуют только в учебном код!!!
# engine = create_engine("postgresql+psycopg2://elena:fastapi123@localhost/fastapi_learning")
# getenv: спроси у окружения DATABASE_URL; если переменной нет — дефолт (живая база)
engine = create_engine(os.getenv("DATABASE_URL", "postgresql+psycopg2://elena:fastapi123@localhost/fastapi_learning"))



class Base(DeclarativeBase):
    pass


class Film(Base):
    __tablename__ = "films"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    year: Mapped[int]
    rating: Mapped[int | None]

Base.metadata.create_all(engine)

class FilmIN(BaseModel):
    title: str
    year: int

# сборка ответа
@app.get("/films")
def film_all():
    with Session(engine) as session:
        films = session.scalars(select(Film)).all()
        return [{"id": f.id, "title": f.title, "year": f.year, "rating": f.rating} for f in films]

@app.get("/films/{film_id}")
def film_one(film_id: int):
    with Session(engine) as session:
        film = session.scalars(select(Film).where(Film.id == film_id)).first()
        if film is None:
            raise HTTPException(status_code=404, detail="Фильм не найден")
        return {"id": film.id, "title": film.title, "year": film.year, "rating": film.rating}



@app.post("/films", status_code=201)    #регистрация пути + метод, код 201 если функция отработала верно
# данные из тела HTTP запроса приходят по пути -> сверяются по чертежу класса FilmIN
# если все ок -> запускается функция и открывается сессия с БД (сессия завершается автоматически)
def film_create(body: FilmIN):
    with Session(engine) as session:
        # вызываем класс Film-чертеж для объекта БД с параметрами (title=body.title, year=body.year)
        # и созраняем результат в переменную. в film у нас сохраняется - title, year
        #  !!! «id появится только после commit — его выдала база» - увидем ID после refresh
        film = Film(title=body.title, year=body.year)
        session.add(film)   # мы добавляем значение объекта БД в памяти пайтон
        session.commit()    # подтверждаем изменения
        session.refresh(film)   # вызываем свежую версию БД
        return {"id": film.id, "title": film.title, "year": film.year}  # возвращаем результат

# Изменение
@app.put("/films/{film_id}", status_code=200)
def film_update(film_id: int, body: FilmIN):
    with Session(engine) as session:
        film = session.scalars(select(Film).where(Film.id == film_id)).first()
        if film is None:
            raise HTTPException(status_code=404, detail="Фильм не найден")
        film.title = body.title
        film.year = body.year
        session.commit()
        session.refresh(film)
        return{"id": film_id, "title": film.title, "year": film.year}

# Удаление
@app.delete("/films/{film_id}", status_code=204)
def film_delete(film_id: int):
    with Session(engine) as session:
        film = session.scalars(select(Film).where(Film.id == film_id)).first()
        if film is None:
            raise HTTPException(status_code=404, detail="Фильм не найден")
        session.delete(film)
        session.commit()
        print(f"Удаленный фильм", [film_id, film.title, film.year])