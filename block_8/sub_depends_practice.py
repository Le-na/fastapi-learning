"""
check_key просят ДВЕ строки — 34 (через get_user) И 35 (сам эндпоинт me).
Обе сработали. Но: первая ВЫЗВАЛА функцию,
а вторая получила УЖЕ ГОТОВЫЙ результат из памяти FastAPI —
    без повторного вызова.
"""

from fastapi import FastAPI, Depends, HTTPException
from typing import Annotated

app = FastAPI()

users = {1: {"key": "secret123", "name": "Елена"},
            2: {"key": "admin999", "name": "Админ"}}
calls = 0

def check_key(key: str):
    global calls
    calls += 1
    print(f"check_key вызван {calls} раз")
    for i in users:
        if key == users[i]["key"]:
            return key
    raise HTTPException(status_code=404, detail="Ключ не зарегистрирован")


def get_user(key: Annotated[str, Depends(check_key)]):
    for i in users:
        if key == users[i]["key"]:
            return users[i]["name"]

@app.get("/me")
async def me(
        user: Annotated[str, Depends(get_user)],
        key: Annotated[str, Depends(check_key)],
):
    return {"user": user, "key": key, "check_key": calls}

