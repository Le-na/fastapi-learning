from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr
from typing import Annotated

app = FastAPI()

#scores. ТЗ просит СПИСОК баллов, где КАЖДЫЙ строго больше нуля
# то есть, список с правилом к каждому элементу
class Competition(BaseModel):
    email: EmailStr
    works: list[str]=Field(min_length=1)
    scores: list[Annotated[int, Field(gt=0)]] #Annotated = тип + правило к нему

@app.post("/applications")
async def competition(application: Competition):
    return application

