from typing import Annotated
from fastapi import APIRouter, Depends

from data.auth import get_current_user
from data.data import CreateRecipe, create_recipe, change_recipes, delete_recipe, my_recipes

close_router = APIRouter(
    tags=["recipes"],
    responses={404: {"description": "Not found"}},
    dependencies=[Depends(get_current_user)],
)



@close_router.post("/recipes", status_code=201)
async def get_create_recipe(new_recipe: CreateRecipe,
                        current_user: Annotated[str, Depends(get_current_user)]):
    return await create_recipe(new_recipe, current_user)


@close_router.delete("/recipes/{id}", status_code=204)
async def get_delete_recipe(id: int,
                            current_user: Annotated[str, Depends(get_current_user)]):
    return await delete_recipe(id, current_user)


@close_router.patch("/recipes/{id}")
async def get_change_recipes(id:int, new_recipe: CreateRecipe,
                             current_user: Annotated[str, Depends(get_current_user)]):
    return await change_recipes(id, new_recipe, current_user)


@close_router.get("/recipes/my")
async def get_my_recipes(current_user: Annotated[str, Depends(get_current_user)]):
    return await my_recipes(current_user)

