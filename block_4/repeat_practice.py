from typing import Annotated
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

class UserIn(BaseModel):
    name: Annotated[str, Field(min_length=2)]
    email: EmailStr
    promo: Annotated[str, Field(min_length=4)]

class UserOut(BaseModel):
    id: int
    name: str
    email: str

@app.post("/webinars", response_model=UserOut, status_code=201)
async def create_user(user_in: UserIn):
    id = 0
    id += 1
    return {"id": id, "name": user_in.name, "email": user_in.email}


@app.delete("/webinars/{id}", status_code=204)
async def delete_user(id: int):
    print("Удалено")