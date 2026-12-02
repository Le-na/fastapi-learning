from fastapi import FastAPI, Depends, HTTPException
from typing import Annotated


app = FastAPI()


async def check_key(key: str):
    if key != "secret123":
        raise HTTPException(status_code=401, detail="Такого ключа не существует")

@app.get("/payments")
async def get_payments(key: Annotated[str, Depends(check_key)]):
    return {"payments": ["Счет №7"]}

