from fastapi import FastAPI, Depends, HTTPException, Header, Query
from typing import Annotated


app = FastAPI()

tokens = {
    "chinchilla": "Настя",
    "jerboa": "Лиля",
    "beaver": "Лена",
}

orders = {
    "Настя": [1762, "medium"],
    "Лиля": [556,"small"],
    "Лена": [231, "large"],

}

def get_current_user(authorization: str | None = Header(default=None)):
    if authorization is None or authorization not in tokens:
        raise HTTPException(status_code=401, detail="Токен отсутствует")
    return tokens[authorization]

@app.get("/me")
async def read_user(current_user: Annotated[str, Depends(get_current_user)]):
    return {"user": current_user}

@app.get("/orders")
async def get_order(current_user: Annotated[str, Depends(get_current_user)]):
    return {"user": current_user, "order": orders[current_user]}
