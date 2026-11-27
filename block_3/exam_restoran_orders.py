from fastapi import FastAPI
from typing import Annotated
from pydantic import EmailStr, BaseModel, Field

app = FastAPI()

class Order(BaseModel):
    name: Annotated[str, Field(min_length=2)]
    email: EmailStr
    quantity_guests: Annotated[int, Field(gt=0)]
    hall: Annotated[str, Field(pattern="^(основной|терраса|вип)$")]
    dish: Annotated[list[str], Field(min_length=1)]
    comment: str | None = None



@app.post("/order")
async def orders(order: Order):
    return order



# @app.post("/order")
# async def order(
#         name: Annotated[str, Query(min_length=2)],
#         email: EmailStr,
#         quantity_guests: Annotated[int, Query(gt=0)],
#         hall: Annotated[str, Query(pattern="^(основной|терраса|вип)$")],
#         dish: Annotated[list[str], Query(min_length=1)],
#         comment: str | None = None,
# ):
#     return {"name": name, "email": email, "quantity_guests": quantity_guests,"hall": hall, "comment": comment, "dish": dish}
#





























































