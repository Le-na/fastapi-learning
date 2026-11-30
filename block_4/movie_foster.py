from enum import Enum
from fastapi import FastAPI, Query
from typing import Annotated


app = FastAPI()

class Genre(str, Enum):
    comedy = "comedy"
    drama = "drama"
    horror = "horror"

@app.get("/movies")
async def movies(
        title: Annotated[str, Query(min_length=2)],
        year: Annotated[int, Query(ge=1900)],
        genre: Genre = Genre.comedy
        ):
    return {"title": title, "year": year, "genre": genre}




#2
# @app.get("/movies")
# async def movies(
#         title: Annotated[str, Query(min_length=2)],
#         year: Annotated[int, Query(ge=1900)],
#         genre: Annotated[str, Query(pattern="^(comedy|drama|horror)$")] = "comedy",
# ):
#     return {"title": title, "year": year, "genre": genre}


#3
# class Movie(BaseModel):
#     title: Annotated[str, Field(min_length=2)]
#     year: Annotated[int, Field(ge=1900)]
#     genre: Annotated[str, Field(pattern="^(comedy|drama|horror)$")]
#
#
# @app.get("/movies")
# async def movies(movie: Movie):
#     return movie
