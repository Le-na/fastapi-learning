"""
Клиент просит суши → функция kitchen стартует
→ срабатывает if
→ raise KitchenError("Кухня закрыта...") —
    функция ОБРЫВАЕТСЯ, объект-тревога летит вверх с текстом внутри
→ FastAPI видит: тревога типа KitchenError, а для неё зарегистрирован ловец
→ вызывает kitchen_handler, отдаёт ему exc (объект с моим сообщением)
→ ловец собирает конверт: 503 + {"message": ...}
→ клиент получает ответ моей формы.

"""


from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

class KitchenError(Exception):
    def __init__(self, message: str):
        self.message = message

@app.exception_handler(KitchenError)
async def kitchen_handler(request: Request, exc: KitchenError):
    return JSONResponse(
        status_code=503,
        content={"message": exc.message}
    )

@app.get("/kitchen")
async def kitchen(dish: str):
    if dish == "суши":
        raise KitchenError("Кухня закрыта, суши будут готовы только завтра")
    return {"dish": dish, "status": "готовим"}