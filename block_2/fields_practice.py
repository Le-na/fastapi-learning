from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI()

# Field -
class Item(BaseModel):
    name: str = Field(min_length=2)     # минимальная длина строк = не короче 2х символов
    price: int = Field(gt=0)    # цена "строго больше" 0(какого-то числа) - это gt=0
    quantity: int = Field(default=1, ge=1)      # "больше или равно" 1го(какого-то числа) ge=1


@app.post("/items")
async def create_item(item: Item):
    return item