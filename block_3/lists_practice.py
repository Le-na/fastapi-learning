from fastapi import FastAPI, Query
from typing import Annotated


app = FastAPI()


#list[str] — тип «список строк»:
# аннотация говорит «этот параметр — много значений сразу»
# пример ?tags=books&tags=film и тд

@app.get("/items")
async def items(
        tags: Annotated[list[str] | None, Query()] = None
):
    return {"tags": tags}