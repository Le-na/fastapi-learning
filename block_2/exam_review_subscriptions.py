from fastapi import FastAPI
from typing import Annotated
from pydantic import EmailStr, BaseModel, Field

app = FastAPI()


#Query - «правила для адресной строки»
# @app.post("/sub")
# async def magazine_sub(
#         name: Annotated[str, Query(min_length=2)],
#         email: EmailStr,
#         magazine_lists: Annotated[list[str], Query(min_length=1)],
#         period_sub: Annotated[int, Query(gt=0)],
#         rate: str = "basic",
#         promocode:  str | None = None,
#         ):
#     return {"name": name, "email": email, "rate": rate,
#             "promocode": promocode, "magazine_lists": magazine_lists,
#             "period_sub": period_sub}
#

#Field — «правила для поля модели».
class Subtitles(BaseModel):
        name: Annotated[str, Field(min_length=2)]
        email: EmailStr
        magazine_lists: Annotated[list[str], Field(min_length=1)]
        period_sub: Annotated[int, Field(gt=0)]
        rate: str = "basic"
        promocode:  str | None = None

@app.post("/sub")
async def magazine_sub(subtitles: Subtitles):
    return {"subtitles": subtitles}
