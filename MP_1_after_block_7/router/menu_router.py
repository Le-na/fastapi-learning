from fastapi import APIRouter
from data.menu import drinks_id, drinks_str, users_drink, delete_order, UserOut, UserIn

router = APIRouter()


@router.get("/{id}")
async def get_router_id(id: int):
    return {"message": drinks_id(id)}


@router.get("/search/{word}")
async def get_router_str(word: str):
    return {"message": drinks_str(word)}

@router.post("/users", response_model=UserOut, status_code=201)
async def get_router_user(user: UserIn):
    return users_drink(user)


@router.delete("/delete/{id}", status_code=204)
async def delete_router_id(id: int):
    return {"message": delete_order(id)}