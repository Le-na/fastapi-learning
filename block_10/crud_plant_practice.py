from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


engine = create_engine("postgresql+psycopg2://elena:fastapi123@localhost/fastapi_learning")



class Base(DeclarativeBase):
    pass

class Plant(Base):
    __tablename__ = "plant"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    colour: Mapped[str]
    price: Mapped[int]

Base.metadata.create_all(engine)


with Session(engine) as session:
    # READ: прочитать все строки и напечатать (id, name, price)
    plants = session.scalars(select(Plant)).all()
    print("Читаем все из таблицы Plant", [(p.id, p.name, p.price) for p in plants])
    # UPDATE: найти калужницу болотную и поменять цену на 500
    plant = session.scalars(select(Plant).where(Plant.name == "калужница болотная")).first()
    old_price = plant.price
    plant.price = 500
    session.commit()
    session.refresh(plant)
    print(f"Меняем цену {old_price} -> {plant.price}")
    # DELETE: удалить первую найденную Кристальную розу
    plant_del = session.scalars(select(Plant).where(Plant.name == "Кристальная роза")).first()
    session.delete(plant_del)
    session.commit()
    print("Удалили:", plant_del.id, plant_del.name, plant_del.colour, plant_del.price)


# Проверить результат psql-ом




