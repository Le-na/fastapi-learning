import uuid
from typing import Annotated

import bcrypt
from fastapi import HTTPException, Header
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from data.data import engine, User



class RegisterUser(BaseModel):
    username: Annotated[str, Field(min_length=2)]
    password: Annotated[str, Field(min_length=6, max_length=64)]



async def register_user(new_user: RegisterUser):
    with (Session(engine) as session):
        # делаем запрос в БД, ищем пользователя username если есть, вернуть ошибку
        find_user = session.scalars(select(User).where(User.username == new_user.username)).first()
        if find_user is not None:
            raise HTTPException(status_code=409, detail="Такой пользователь уже зарегистрирован")
        bytes_password = new_user.password.encode()
        hash = bcrypt.hashpw(bytes_password, bcrypt.gensalt())  #сейчас байтовый хеш
        user  =  User(username=new_user.username, hash_password=hash.decode())  #строковый хеш
        session.add(user)
        session.commit()
        session.refresh(user)
        return {"id": user.id, "username": user.username}


tokens = {}

class LoginIn(BaseModel):
    # клиент присылает имя и паролль в ТЕЛЕ
    username: str
    password: str



async def login(login_in: LoginIn):
    with (Session(engine) as session):
        # 1) такой пользователь есть?
        user_name = session.scalars(select(User).where(User.username == login_in.username)).first()
        if user_name is None:
            raise HTTPException(status_code=401, detail="Неверный логин")
        # 2) пароль подходит? сверяем пароль с ХЕШЕМ (а не пароль с паролем)
        if not bcrypt.checkpw(login_in.password.encode(), user_name.hash_password.encode()):
            raise HTTPException(status_code=401, detail="Неверный пароль")
    # 3) выдаем НОВЫЙ случаный токен и РЕРИСТРИРУЕМ его в tokens
    token = uuid.uuid4().hex
    tokens[token] = login_in.username
    # клиент забирает токен и дальше ходит с ним в заголовке
    return {"user": login_in.username, "access_token": token}



# Читает заголовок Authorization, сверяет со своим токеном
def get_current_user(authorization: str | None = Header(default=None)):
    if authorization is None or authorization not in tokens:
        raise HTTPException(status_code=401, detail="Нужен токен")
    #     # зависимость ВЫТАСКИВАЕТ пользователя из токена и ОТДАЁТ эндпоинту
    return tokens[authorization]

