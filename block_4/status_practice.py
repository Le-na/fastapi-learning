from fastapi import FastAPI

app = FastAPI()

@app.post("/tickets/", status_code=201)
async def create_ticket():
    return {"message": "Ticket создан"}

"""
ответы на курлы 
{"message":"Ticket создан"}
[код: 201]

[код: 204]


мы назначили статус код 204
и сообщение {"message": f"Ticket {ticket_id} удален"} не появилось
все из-за статуса 204 = «сделано, отвечать нечем»
Хочешь что-то сказать клиенту — не назначай 204. 

"""
@app.delete("/tickets/{ticket_id}", status_code=204)
async def delete_ticket(ticket_id: int):
    return {"message": f"Ticket {ticket_id} удален"}
