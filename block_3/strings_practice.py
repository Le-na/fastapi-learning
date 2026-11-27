from typing import Annotated
from fastapi import FastAPI, Query


app = FastAPI()

# Маска(pattern)
#  ^ — «начало строки»
#  [a-z0-9] — один символ: маленькая латинская буква ИЛИ цифра
#  + — «сколько угодно таких символов, но минимум один»
#  $ — «конец строки»

@app.get("/register")
async def register(
        name: Annotated[str, Query(min_length=2, max_length=20)] = "guest",
        # nickname: Annotated[str, Query(pattern="^[a-zA-Z0-9]+$")]="user01",
        # ограниечение через "ИЛИ" +|
        # если писать без скобок, то наличие символов (!"№??) тоже с кодом 200. "^[a-zA-Z0-9]+|[a-z0-9]+|[A_Z0-9]+)$"]="user01"
        nickname: Annotated[str, Query(pattern="^([a-zA-Z0-9]+|[a-z0-9]+|[A_Z0-9]+)$")]="user01",

        # эксперимент не дал результата. В этом случае проверка будет проходить только в том случае,
        # если мы будем водить цифры и символы. Так как такое перечисление ограничений будет = знаку "И"
        # curl -s -w '\n[код: %{http_code}]\n' 'http://127.0.0.1:8000/register?nickname=bob'
        # {"detail":[{"type":"string_pattern_mismatch","loc":["query","nickname"],"msg":"String should match pattern '^[A-Z0-9]+$'","input":"bob","ctx":{"pattern":"^[A-Z0-9]+$"}}]}
        # [код: 422]
        # curl -s -w '\n[код: %{http_code}]\n' 'http://127.0.0.1:8000/register?nickname=123'
        # {"name":"guest","nickname":"123"}
        # [код: 200]
        # nickname: Annotated[str, Query(pattern="^[a-zA-Z0-9]+$"),
        #                             Query(pattern="^[a-z0-9]+$"),
        #                             Query(pattern="^[A-Z0-9]+$")]="user01",

):
    return {"name": name, "nickname": nickname}
