from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI()

breads = {
    1: "Багет",
    2: "Бриошь",
    3: "Чиабатта"
}

@app.get("/breads")
async def get_bread(word: str):
    backery=[]
    for i in breads:
        if word in breads[i]:
            backery.append(breads[i])
    return {"breads": backery}


@app.get("/breads/{bread_id}")
async def get_bread_id(bread_id: int):
    if bread_id not in breads:
        raise HTTPException(status_code=404, detail="Такого хлеба не существует")
    return {"bread_id": bread_id, "breads": breads[bread_id]}


class BreadIsClosed(Exception):
    def __init__(self, message: str):
        self.message = message


@app.exception_handler(BreadIsClosed)
async def bread_is_closed(request: Request, exc: BreadIsClosed):
    return JSONResponse(
        status_code=503,
        content={"message": exc.message}
    )


@app.get("/status")
async def status():
    raise BreadIsClosed("Пекарня закрыта")




