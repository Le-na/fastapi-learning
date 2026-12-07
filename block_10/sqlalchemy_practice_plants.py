from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


engine = create_engine('sqlite:///plants.db')


class Base(DeclarativeBase):
    pass


class Plants(Base):
    __tablename__ = 'plants'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    year: Mapped[int]
    comment: Mapped[str | None]
    price: Mapped[int]


Base.metadata.create_all(engine)
print("Таблица plants создана в plants.db")