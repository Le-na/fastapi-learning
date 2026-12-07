from sqlalchemy import create_engine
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
    plant = Plant(name= "калужница болотная", colour= "желтый", price = "1000000" )
    session.add(plant)
    plant = Plant(name="Кристальная роза", colour="белый", price="300")
    session.add(plant)
    session.commit()
    # session.close() не нужен, блок with сам закрывает диалог в конце
    print("Сохранено в PostgreSQL:", plant.id, plant.name, plant.colour, plant.price)
