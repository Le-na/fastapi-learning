from fastapi import APIRouter
from fastapi import Depends
from typing import Annotated
from data.menu import (drinks_id, drinks_str,
                       users_drink, delete_order,
                       check_key, UserIn, UserOut)

router = APIRouter()


@router.get("/{id}")
async def get_router_id(id: int):
    return {"message": drinks_id(id)}


@router.get("/search/{word}")
async def get_router_str(word: str):
    return {"message": drinks_str(word)}

@router.post("/users", response_model=UserOut, status_code=201)
async def get_router_user(
        key: Annotated[str, Depends(check_key)],
        user: UserIn
):
    return users_drink(user)


@router.delete("/delete/{id}", status_code=204)
async def delete_router_id(
        key: Annotated[str, Depends(check_key)],
        id: int
):
    return {"message": delete_order(id)}    # клиент никогда не увидет message