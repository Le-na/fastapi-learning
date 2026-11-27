from fastapi import FastAPI, Query  # импорт
from typing import Annotated    #импорт

app = FastAPI()     # создание приложения

@app.get("/products")   # декоратор который регистрирует пару метод + путь
#функция принимает query-параметры, делает проверку типов, размера чисел
#затем функция возвращает пайтон словарь с ключами, который FastAPI превращает в json
async def products(
        # price_max: int = Query(le = 1000),   # старый стиль
        price_max: Annotated[int, Query(le=1000)],  #тип int, le <= 1000. Обязательный параметр
        page: Annotated[int, Query(ge = 1)] = 1     #тип int, ge >= 1, дефолт 1. Необязательный параметр
            ):
    return {"price_max": price_max, "page": page}