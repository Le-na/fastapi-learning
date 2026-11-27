from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()

"""
ТЗ:
city — любой город, от 2 до 20 символов
days — прогноз на сколько дней: от 1 до 14
scale — шкала: ТОЛЬКО слова "celsius" или "fahrenheit"
"""
@app.get("/weather")
async def weather(
    city: Annotated[str, Query(min_length=2, max_length=20)] = "moscow",
    days: Annotated[int, Query(gt=0, le=14)] = 7,
    scale: Annotated[str, Query(pattern="^(celsius|fahrenheit)$")] = "celsius",
):
    return {"city": city, "days": days, "scale": scale}

