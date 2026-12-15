"""

ТЗ «Секретная страница»: GET /secret — защищённый эндпоинт.
Читает заголовок Authorization, сверяет со своим токеном
неверный или отсутствующий → 401 с твоим текстом. Ответ при верном токене —
придумай сам. Файл: block_11/secret_practice.py (или своё имя).
"""


from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

@app.get("/secret")
async def read_profile(authorization: str | None = Header(default = None)):
    if authorization != "Fufu era":
        raise HTTPException(status_code=401, detail="Пришлите заголовок")
    return {"name": "Елена", "course": "FastAPI"}