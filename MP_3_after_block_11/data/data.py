"""
Концепция:
сервис, в котором пользователи могут публиковать рецепты,
просматривать общую витрину и управлять собственными рецептами после авторизации.


что будет храниться в базе
1)таблица Users. id, username, hash_password

2) Таблица с рецептами:
id,
user_id
название рецепта
категория
краткое описание
ингридиенты
приготовление


- связь между таблицами - One-to-Many (один ко многим).


API проекта
Метод	Endpoint	Назначение
POST	/auth/register	Регистрация
POST	/auth/login	Авторизация
GET	/recipes	Общая витрина
GET	/recipes/	Детали рецепта
GET	/recipes/search	Поиск
POST	/recipes	Создание
PATCH	/recipes/	Изменение
DELETE	/recipes/	Удаление

Порядок реализации
1. Создать структуру проекта.
2. Спроектировать две таблицы и связь.
3. Подключить PostgreSQL через SQLAlchemy.
4. Реализовать регистрацию и хеширование паролей.
5. Реализовать логин и UUID-токены.
6. Сделать открытую витрину.
7. Защитить CRUD через dependencies.
8. Написать тесты с отдельной базой.
9. Проверить все требования ТЗ.
"""
from typing import Annotated

from fastapi import HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, ForeignKey, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
import os


engine = create_engine(os.getenv("DATABASE_URL", "postgresql+psycopg2://elena:fastapi123@localhost/recepies_database"))

class Base(DeclarativeBase):
    pass


# Когда мы пишем relationship, мы не создаём дополнительную колонку и не переносим рецепты
# в таблицу пользователей. Мы говорим SQLAlchemy:
# «У этого пользователя есть связанные с ним рецепты.
# Позволь мне обращаться к ним через объект User».


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    # Mapped[list["Recipe"]] — это аннотация для User.recipes
    recipes: Mapped[list["Recipes"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )
    username: Mapped[str] = mapped_column(unique=True)
    hash_password: Mapped[str]      #здесь хранить хеш


#"ForeignKey(""users.id"")"	Связывает recipes.user_id с users.id
# User.recipes	Позволяет получить все рецепты пользователя
# Recipe.user	Позволяет получить владельца рецепта
class Recipes(Base):
    __tablename__ = "recipes"
    id: Mapped[int] = mapped_column(primary_key=True)   # id рецепта хранится в таблице "recipes"
    # user_id - ссылка на пользователя
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))    # ЗНАЧЕНИЕ совпадает с user.id из таблицы  "users". id юзера физически хранится в таблице "recipes"
    user: Mapped["User"] = relationship(back_populates="recipes")   # описание отношений между таблицами(колонка не создается)
    title: Mapped[str]
    category: Mapped[str]
    description: Mapped[str]
    ingredients: Mapped[str]
    haw_make_it: Mapped[str]


Base.metadata.create_all(engine)



# GET	/recipes/my	Витрина пользователя
async def my_recipes(current_user: str):
    with Session(engine) as session:
        recipes = session.scalars(select(Recipes).where(Recipes.user_id == current_user)).all()
        return recipes


# GET	/recipes	Общая витрина
async def list_recipes():
    with Session(engine) as session:
        recipes = session.scalars(select(Recipes)).all()
        return recipes


# GET	/recipes/search	Поиск
async def search_recipes(word: str):
    with Session(engine) as session:
        search = session.scalars(select(Recipes).where(Recipes.title.icontains(word))).all()
        return search




# GET	/recipes/	Детали рецепта по id     вернули пустой список
async def detail_recipe(id: int):
    with Session(engine) as session:
        detail = session.scalars(select(Recipes).where(Recipes.id == id)).first()
        if detail is None:
            raise HTTPException(status_code=404, detail="Рецепт не найден")
        return detail



class CreateRecipe(BaseModel):
    title: str
    category: str
    description: str
    ingredients: str
    haw_make_it: str


# POST	/recipes	Создание
async def create_recipe(new_recipe: CreateRecipe,
                        current_user: str):
    with Session(engine) as session:
        recipe= Recipes(user_id=current_user, title=new_recipe.title, category=new_recipe.category,
                    description=new_recipe.description, ingredients=new_recipe.ingredients,
                        haw_make_it=new_recipe.haw_make_it)
        session.add(recipe)       #add кладет только 1 объект
        session.commit()
        session.refresh(recipe)
        return recipe


# PATCH	/recipes/	Изменение
async def change_recipes(id:int, new_recipe: CreateRecipe, current_user: str):
    with Session(engine) as session:
        change_recipe = session.scalars(select(Recipes).where(Recipes.id == id)).first()
        if change_recipe is None:
            raise HTTPException(status_code=404, detail="Рецепт не найден")
        if change_recipe.user_id != current_user:
            raise HTTPException(status_code=403, detail="Это не ваш рецепт")
        change_recipe.title = new_recipe.title
        change_recipe.category = new_recipe.category
        change_recipe.description = new_recipe.description
        change_recipe.ingredients = new_recipe.ingredients
        change_recipe.haw_make_it = new_recipe.haw_make_it
        session.commit()
        session.refresh(change_recipe)
        return change_recipe



# DELETE	/recipes/	Удаление
async def delete_recipe(id: int, current_user: str):
    with Session(engine) as session:
        recipe = session.scalars(select(Recipes).where(Recipes.id == id) ).first()
        if recipe is None:
            raise HTTPException(status_code=404, detail="Рецепт не найден")
        if recipe.user_id != current_user:
            raise HTTPException(status_code=403, detail="Это не ваш рецепт")
        session.delete(recipe)
        session.commit()