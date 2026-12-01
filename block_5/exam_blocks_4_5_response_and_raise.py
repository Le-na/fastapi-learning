"""
Магазин настольных игр
"""

from fastapi import FastAPI, HTTPException
from typing import Annotated
from pydantic import BaseModel, Field

app = FastAPI()


games = {
    1: "Jumanji",
    2: "Memo",
    3: "Экивоки",
    4: "Шахматы",
    5: "Нарды",
}


class UserIn(BaseModel):
    title: Annotated[str, Field(min_length=2)]
    players: Annotated[int, Field(gt=0)]
    secret_code: Annotated[str, Field(min_length=4)]
    publisher: str | None = None

class UserOut(BaseModel):
    id: int
    title: Annotated[str, Field(min_length=2)]
    players: Annotated[int, Field(gt=0)]
    publisher: str | None = None

@app.post("/games", response_model=UserOut, status_code=201)
async def create_game(user: UserIn):
    id = 0
    if user:
        id += 1
    return {"id": id, "title": user.title, "players": user.players, "publisher": user.publisher}


@app.get("/games/search")
async def get_games(word: str):
    found_games = []
    for g in games:
        if word in games[g]:
            found_games.append(games[g])
    return {"games": found_games}


@app.get("/games/{id}")
async def get_game(id: int):
    if id not in games:
        raise HTTPException(status_code=404, detail="В коллекции нет такой игры")
    return {"id": id, "title": games[id]}


