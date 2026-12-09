# вначале создаем новую отдельную тестовую базу данных.


# пароли в коде присутствуют только в учебном код!!!
#ПЕРВОЙ строкой, задаются переменные окружения: os.environ[«DATABASE_URL»] = «адрес тестовой базы»
# иначе тест сотрет живые данные из БД

import os
os.environ["DATABASE_URL"] = "postgresql+psycopg2://elena:fastapi123@localhost/fastapi_test"  # ДО импорта app!


import pytest
from fastapi.testclient import TestClient
from block_10.API_film import app, Base, engine  # app уже смотрит на ТЕСТОВУЮ базу


# fixture - подготовка перед каждым тестом
@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(engine)  #стереть таблицу
    Base.metadata.create_all(engine)    # создать новую таблицу
    yield

@pytest.fixture()
def client():
    return TestClient(app)


def test_list_empty(client):
    resp = client.get("/films")
    assert resp.status_code == 200
    assert resp.json() == []    # пустой список значит что база пустая

def test_create(client):
    resp = client.post("/films", json={"title": "Матрица", "year": 1999})
    assert resp.status_code == 201
    assert resp.json() == {"id": 1, "title": "Матрица", "year": 1999}

def test_missing_404(client):
    resp = client.get("/films/777")
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Фильм не найден"}
