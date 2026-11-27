from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()



class A(BaseModel):
    modul_name: str
    priority: int = Field(gt=0)

class B(BaseModel):
    name: str = Field(min_length=2)
    email: EmailStr
    track: str = Field(default="backend")
    comment: str | None = None
    modul_list: list[A] = Field(min_length=1)




@app.post("/enroll")
async def maraphone_list(lists: B):
    return lists