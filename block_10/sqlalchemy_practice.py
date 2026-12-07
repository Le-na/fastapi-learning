from sqlalchemy import create_engine    #соединение с базой
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column # чертёж и полки-колонки


# Соединение с базой. sqlite - база-Файл (для PostgreSQL  будет строка с адресом)
engine = create_engine("sqlite:///films.db")


# ЧЕРТЁЖ: все классы-таблицы наследуются от Base
class Base(DeclarativeBase):
    pass


# Модель = чертеж ТАБЛИЦЫ (как BaseModel - чертеж JSON, но для базы)
class Films(Base):
    __tablename__ = "films"     # имя таблицы в базе
    id: Mapped[int] = mapped_column(primary_key=True)   # номерок: колонка, которая нумерует строки
    title: Mapped[str | None]  # колонка: строка (без Not null)
    year: Mapped[int]   # колонка: целое число (Not null)



# Создать таблицу: по всем чертежам 1 раз
Base.metadata.create_all(engine)    #сборщик создает только то, чего еще нет
print("Таблица films создана в films.db")