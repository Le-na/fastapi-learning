"""
Роутер магазина игр:
пути БЕЗ общего куска — его добавит главный файл (main_prefix.py)

"""


from fastapi import APIRouter

router = APIRouter()

@router.get("/{game_id}")
async def get_game(game_id: int):
    return {"game_id": game_id}

@router.get("/search/{word}")
async def get_search_word(word: str):
    return {"found": word}

