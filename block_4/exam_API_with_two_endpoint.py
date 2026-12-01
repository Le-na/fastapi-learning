from fastapi import FastAPI
from typing import Annotated
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()


class UserIn(BaseModel):
    name: Annotated[str, Field(min_length=2)]
    email: EmailStr
    password: Annotated[str, Field(min_length=6)]
    number: str | None = None
    city: str | None = None


class UserOut(BaseModel):
    id: int
    name: Annotated[str, Field(min_length=2)]
    email: EmailStr
    number: str | None = None


@app.post("/users", response_model=UserOut, status_code=201)
async def create_user(user: UserIn):
    id = 0
    if user:
        id += 1
    return {"id":id, "name": user.name, "email": user.email, "number": user.number}


@app.delete("/users/{id}", status_code=204)
async def delete_user(id: int):
    return {"id": id}