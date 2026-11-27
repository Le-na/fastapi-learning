from typing import Annotated    # импорт контейнера Annotated
from fastapi import FastAPI, Query  # импорт


app = FastAPI()     # создания приложения FastAPI

@app.get("/feedback")   # инициализация/создание пути

#создание метода feedback
# name: условия - используем str с длиной от 2х до 30 символов
# channel: условия - испольем str и только маленькие латинские буквы или дефолт "email"
async def feedback(
        name: Annotated[str, Query(min_length=2, max_length=30)],
        channel: Annotated[str, Query(pattern="^[a-z]+$")] = "email",
):
    return {"name": name, "channel": channel}   #возвращение JSON


