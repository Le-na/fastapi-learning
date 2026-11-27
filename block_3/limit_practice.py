from typing import Annotated
from fastapi import FastAPI, Query


app = FastAPI()

@app.get("/search")
async def search(
        word: str,
        limit: Annotated[int, Query(ge=1, lt=100)] = 10):
    return {"word": word, "limit": limit}


