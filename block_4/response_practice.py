"""
Вход проверяет только UserIn.
А UserOut включается на выходе.


клиент шлет тело ->
-> UserIn проверяет тело до запуска функции, если ошибка, тогда функция не вызывается
-> вызывается функция чтото делает (у нас это return)
-> если все ок вызывается response_model=UserOut
-> отрабатывает UserOut
-> и клиент получает ответ

"""
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class UserIn(BaseModel):
    username: str
    password: str
    email: str
    is_admin: bool = False


class UserOut(BaseModel):
    username: str
    email: str

@app.post("/users/", response_model=UserOut)
async def create_user(user: UserIn):
    return user