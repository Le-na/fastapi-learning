from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class OrderIn(BaseModel):
    item:str
    qty: int

class OrderOut(BaseModel):
    id: int
    item: str
    qty: int


@app.post("/orders/", response_model=OrderOut)
async def create_order(order: OrderIn):
    id = 0
    if order:
        id += 1
    return {"id": id, "item": order.item, "qty": order.qty}
# мы не можем вернуть return order -будет ошибка 500 сервера
#return order = верни заказ как есть, но для формирования ответа требуется id
# и id мы можем добавить только так return {"id": id, "item": order.item, "qty": order.qty}