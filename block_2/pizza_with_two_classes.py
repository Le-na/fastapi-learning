from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Item(BaseModel):
    name: str  # обязательное поле
    quantity: int = 1  # дефолт 1

class Order(BaseModel):
    customer: str
    items: list[Item]

@app.post("/order")
async def order(order: Order):
    return order


