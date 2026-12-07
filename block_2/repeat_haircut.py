from fastapi import FastAPI
from typing import Annotated
from pydantic import BaseModel, Field

app = FastAPI()

class Order(BaseModel):
    client: Annotated[str, Field(min_length=2)]
    master: Annotated[str, Field(min_length=2)]
    minutes: Annotated[int, Field(ge=30)]
    promo: str
    phone: str | None = None

@app.post("/haircut", status_code=201)
async def haircut(order: Order):
    return {"client": order.client,
            "master": order.master,
            "minutes": order.minutes,
            "phone": order.phone}