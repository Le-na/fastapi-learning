from fastapi import APIRouter
from data.data import list_recipes, search_recipes, detail_recipe, delete_recipe, CreateRecipe, change_recipes

router = APIRouter(
    tags=["recipes"]
)


@router.get("/recipes")
async def get_list_recipes():
    return await list_recipes()


@router.get("/recipes/search")
async def get_search_recipes(word: str):
    return await search_recipes(word)


@router.get("/recipes/{id}")
async def get_detail_recipe(id: int):
    return await detail_recipe(id)
