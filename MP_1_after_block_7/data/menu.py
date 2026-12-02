from fastapi import HTTPException
from pydantic import BaseModel, Field
from typing import Annotated

menu = {
    1: {"name": "Глинтвейн", "price": 400},
    2: {"name": "Портвейн", "price": 350},
    3: {"name": "Вино", "price": 570},
    4: {"name": "Бренди", "price": 300},
    5: {"name": "Джин", "price": 300},
}

secrets = {"key": "xuxu123"}


def drinks_id(id: int):
    if id in menu:
        return menu[id]
    else:
        raise HTTPException(status_code=404, detail='Такого напитка нет')

def drinks_str(word: str):
    found_drink = []
    for i in menu:
        if word in menu[i]["name"]:
            found_drink.append(menu[i])
    return found_drink

def check_key(key: str):
    if key == secrets["key"]:
        return key
    raise HTTPException(status_code=401, detail="Такого ключа не существует")



class UserIn(BaseModel):
    drink: Annotated[str, Field(min_length=2)]
    size: Annotated[str, Field(pattern="^(small|medium|large)$")]
    client: Annotated[str, Field(min_length=2)]
    promo: Annotated[str, Field(min_length=4)]
    comment: str | None = None


class UserOut(BaseModel):
    id: int
    drink: str
    size: str
    client: str
    comment: str | None = None

# class UserOut(BaseModel):
#     id: int
#     drink: Annotated[str, Field(min_length=2)]
#     size: Annotated[str, Field(pattern="^(small|medium|large)$")]
#     client: Annotated[str, Field(min_length=2)]
#     comment: str | None = None

def users_drink(
        user: UserIn
):
    id = 0
    if user:
        id += 1
    return {"id": id, "drink": user.drink, "size": user.size, "client": user.client, "comment": user.comment}


def delete_order(
        order_id: int
):
    return {"id": order_id}