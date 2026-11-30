from fastapi import FastAPI, HTTPException

app = FastAPI()

orders = {
    1: "Роти",
    2: "Грибной крем суп",
    3: "Дранники с красной рыбой",
    4: "Ньоки",
    5: "Рыбный тартар",
}

@app.get("/orders/{order_id}")
async def get_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    return {"order_id": order_id, "order": orders[order_id]}
