import uuid # стандартная библиотека: генератор случайных уникальных строк
from typing import Annotated

import bcrypt
from fastapi import Depends, FastAPI, HTTPException, Header
from pydantic import BaseModel

app = FastAPI()

# "база" пользователей: имя -> ХЕШ пароля (без самого пароля)
# это заранее посчитанный хеш пароля fufu-2026
users = {
    "elena": b"$2b$12$R2tS/95ftSqLZ5HFKxRR2.43oIa5rOIMczd5.tF8sVgGzG8/WquTG",
    "marina": b"$2b$12$xB779OOETGKJOra57oKZUe9hjyuctoxCb6KfFqI4TGv1k/WsQLPvi"
}

# "база" выданых токенов: пока Пустая - ее заполнит login
tokens = {}

class LoginIn(BaseModel):
    # клиент присылает имя и паролль в ТЕЛЕ
    username: str
    password: str

@app.post("/login")
async def login(login_in: LoginIn):
    # 1) такой пользователь есть?
    if login_in.username not in users:
        raise HTTPException(status_code=401, detail="Нет такого пользователя")
    # 2) пароль подходит? сверяем пароль с ХЕШЕМ (а не пароль с паролем)
    if not bcrypt.checkpw(login_in.password.encode(), users[login_in.username]):
        raise HTTPException(status_code=401, detail="Неверный пароль")
    # 3) выдаем НОВЫЙ случаный токен и РЕРИСТРИРУЕМ его в tokens
    token = uuid.uuid4().hex # 32 случайных шестнадцатеричных символа
    tokens[token] = login_in.username
    # клиент забирает токен и дальше ходит с ним в заголовке
    return {"user": login_in.username, "access_token": token}


def get_current_user(authorization: str | None = Header(default=None)):
    if authorization is None or authorization not in tokens:
        raise HTTPException(status_code=401, detail="Нужен токен")
    return tokens[authorization]

@app.get("/me")
async def read_me(current_user: Annotated[str, Depends(get_current_user)]):
    return {"user": current_user}

