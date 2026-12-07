from sqlalchemy import create_engine, select    #запрос на выборку строк
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


engine= create_engine("postgresql+psycopg2://elena:fastapi123@localhost/fastapi_learning")


class Base(DeclarativeBase):
    pass


class Film(Base):
    __tablename__ = "films"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    year: Mapped[int]


Base.metadata.create_all(engine)

with Session(engine) as session:
    # READ: выбрать строки
    # scalars: достать сами строки-объекты, без обертки
    # select: достань СТРОКИ из таблицы Film
    films = session.scalars(select(Film)).all()
    print("Читаем все:", [(f.id, f.title, f.year) for f in films])
    # UPDATE: изменять строки (не табл)
    # .where фильтр (== WHERE в SQL)
    # .first - дай первую из найденых
    film = session.scalars(select(Film).where(Film.title == "Матрица")).first()
    old_year = film.year
    film.year = 2003    # меняем значение у ОБЪЕКТА В ПАМЯТИ у пайтон. База изменения еще не увидела
    session.commit()    # момент когда изменения уезжают в базу
    session.refresh(film)   # REFRESH: перечитать объект из базы (свежая копия)
    print(f"Меняем код: {old_year} -> {film.year}")
    # DELETE: удалить строки
    # victim - удаляем (первой найденную) строку с годом 2003
    victim = session.scalars(select(Film).where(Film.year == 2003)).first()
    session.delete(victim)  # пометить к удалению (пометка у ОБЪЕКТА В ПАМЯТИ)
    session.commit()    # запись = строка исчезла из базы
    print("Удалили:", victim.id ,victim.title)