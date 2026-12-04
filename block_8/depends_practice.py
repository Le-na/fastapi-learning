from fastapi import FastAPI, Depends, HTTPException
from typing import Annotated

app = FastAPI()


def check_key(key: str):
    if key != "secret123":
        raise HTTPException(status_code=401, detail="Неверный ключ доступа")
    return key


@app.get("/menu")
async def get_menu(key: Annotated[str, Depends(check_key)]):
    return {"key": key, "menu": ["Латте", "Капучинко"]}

@app.get("/orders")
async def get_orders(key: Annotated[str, Depends(check_key)]):
    return {"orders": ["Заказ №1"]}