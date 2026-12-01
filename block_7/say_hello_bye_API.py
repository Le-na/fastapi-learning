"""
при старте сервер выполняет строку import и открывает greet_module
забирает от туда hello и bye, welcome. вносит их в память главного файла.
затем затем поступает по пути запрос с именем и ответ используя
наши импортированные функции.
в docs/ отображены 3 эндпоинта

"""
from fastapi import FastAPI
from data.greet_module import hello, bye, welcome

app = FastAPI()


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": hello(name)}


@app.get("/bye/{name}")
async def say_bye(name: str):
    return {"message": bye(name)}

@app.get("/welcome/{name}")
async def say_welcome(name: str):
    return {"message": welcome(name)}