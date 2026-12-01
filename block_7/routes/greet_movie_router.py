from fastapi import APIRouter
from data.greet_movies import movie_id, movie_search

router = APIRouter()



@router.get("/{id}")
async def say_movie(id: int):
    return {"message": movie_id(id)}

@router.get("/search/{word}")
async def say_movie_search(word: str):
    return {"message": movie_search(word)}




# полный путь
# from fastapi import APIRouter
# from data.greet_movies import movie_id, movie_search
#
# router = APIRouter()
#
#
#
# @router.get("/movie/{id}")
# async def say_movie(id: int):
#     return {"message": movie_id(id)}
#
# @router.get("/movie_search/{word}")
# async def say_movie_search(word: str):
#     return {"message": movie_search(word)}
