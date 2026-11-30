from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

films = {1: "Матрица", 2: "Титаник"}    # словарь-"база"

@app.get("/films/{film_id}")    # эндпоинт с path-параметром
def get_film(film_id: int):
    return {"film_id": film_id, "title": films[film_id]}


# Жесткая проверка: статус + все тело целиком, до последнего поля
def test_full():
    client = TestClient(app)
    response = client.get("/films/1")
    assert response.status_code == 200
    assert response.json() == {"film_id": 1, "title": "Матрица"}


# Мягкая проверка: глядит только на одно поле, остальное не проверяет
def test_film_field():
    client = TestClient(app)
    response = client.get("/films/2")
    assert response.status_code == 200
    assert response.json()["title"] == "Титаник"

def test_abc():
    client = TestClient(app)
    response = client.get("/films/abc")
    assert response.status_code == 422
