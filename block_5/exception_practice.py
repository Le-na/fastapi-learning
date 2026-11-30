from fastapi import FastAPI, HTTPException

app = FastAPI()

films = {
    1: "Интерстеллар",
    2: "Матрица",
    3: "бегущий по лезвию"
}

@app.get("/films/{film_id}")
async def get_film(film_id: int):
    if film_id not in films:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    return {"film_id":film_id, "title": films[film_id]}