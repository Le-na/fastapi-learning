from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

engine = create_engine("postgresql+psycopg2://elena:fastapi123@localhost/fastapi_learning")


class Base(DeclarativeBase):
    pass

class Film(Base):
    __tablename__ = "films"
    id: Mapped[int] = mapped_column(primary_key=True)  # номерок выдаёт САМА база при сохранении
    title: Mapped[str]
    year: Mapped[int]


Base.metadata.create_all(engine)

with Session(engine) as session:
    film = Film(title="Матрица", year="1999")
    session.add(film)
    session.commit()
    print("Сохранено в PostgreSQL:", film.id, film.title, film.year)