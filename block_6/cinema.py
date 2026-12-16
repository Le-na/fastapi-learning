from fastapi import FastAPI, HTTPException

app = FastAPI()

films = {
    1: "Побег из Шоушенка, 1994",
    2: "Крестный отец, 1972",
    3: "Темный рыцарь, 2008",
    4: "Криминальное чтиво, 1994",
    5: "Зеленая миля, 1999",
    6: "Властелин колец: Возвращениее короля, 2003",
    7: "Интерстеллар, 2014",
    8: "Апокалипсис сегодня, 1979",
    9: "Бойцовский клуб, 1999",
    10: "1+1, 2011"
}


@app.get("/films/search")
async def search_films(word: str):
    film = []
    for i in films:
        if word in films[i]:
            film.append(films[i])
    return film


@app.get("/films/{id}")
async def get_film(id: int):
    if id not in films:
        raise HTTPException(status_code=404, detail="Такого фильма не существует")
    return films[id]

