from fastapi import FastAPI
from pydantic import BaseModel

class Order(BaseModel):
    name: str   # обязательное поле
    size: str = "L"     # дефолт "L"
    quantity: int = 1   # дефолт 1
    comment: str | None=None    #  необязательное, либо текст либо null

app = FastAPI()

@app.post("/orders")
async def orders(order: Order):
    return order


