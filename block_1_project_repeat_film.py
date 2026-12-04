from fastapi import FastAPI, Query, HTTPException
from typing import Annotated

from typer import params

app= FastAPI()


films = {
    1: {"en": "Matrix", "ru": "Матрица"},
    2: {"en": "Blade Runner", "ru": "Бегущий по лезвию"},
    3: {"en": "Neuromancer", "ru": "Нейромант"}
}


@app.get("/films/{film_id}")
async def get_film(film_id: int,
                   lang: str = "ru",
                   ):
    if film_id not in films:
        raise HTTPException(status_code=404, detail="Нет такого фильма")
    if film_id in films and lang == "en":
        return {"film": films[film_id]["en"], "language": lang}
    return {"film": films[film_id]["ru"], "language": lang}


