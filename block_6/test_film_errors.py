from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()

films = {1: "Матрица", 2: "Титаник"}

@app.get("/films/{film_id}")
def get_film(film_id: int):
    if film_id not in films:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    return {"film_id": film_id, "title": films[film_id]}

# проверяет что все работает верно
def test_film_found():
    client = TestClient(app)
    response = client.get("/films/1")
    assert response.status_code == 200

# Проверяет код 404 и тест из detail
def test_film_not_found():
    client = TestClient(app)
    response = client.get("/films/99")
    assert response.status_code == 404
    assert response.json()["detail"] == "Фильм не найден"

# Проверяет тип path-параметра. Присылаем буквы вместо числа
def test_film_wrong_type():
    client = TestClient(app)
    response = client.get("/films/abc")
    assert response.status_code == 422
