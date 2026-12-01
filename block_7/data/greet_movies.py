from fastapi import HTTPException

movies = {
    1: "Матрица",
    2: "Бегущий по лезвию",
    3: "Киберпанк",

}

def movie_id(id: int):
    if id in movies:
        return movies[id]
    else:
        raise HTTPException(status_code=404, detail="Фильм не найден")


def movie_search(word: str):
    found_movie = []
    for i in movies:
        if word in movies[i]:
            found_movie.append(movies[i])
    return found_movie
