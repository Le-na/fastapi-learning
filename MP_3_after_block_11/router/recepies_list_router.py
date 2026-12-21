from typing import Annotated

from fastapi import APIRouter, Depends

from data.auth import login, get_current_user
from data.data import list_recipes, search_recipes, detail_recipe, CreateRecipe
from router.recepies_closed_router import close_router

router = APIRouter()


@router.get("/recipes")
async def get_list_recipes():
    return await list_recipes()


@router.get("/recipes/search")
async def get_search_recipes(word: str):
    return await search_recipes(word)


@router.get("/recipes/{id}")
async def get_detail_recipe(id: int):
    return await detail_recipe(id)

@close_router.post("/recipes", status_code=201)
async def get_create_recipe(new_recipe: CreateRecipe,
                        current_user: Annotated[str, Depends(get_current_user)]):
    return await create_recipe