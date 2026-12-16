from fastapi.testclient import TestClient
from block_6.cinema import *

def test_get_film():
    client = TestClient(app)
    response = client.get("/films/4")
    assert response.status_code == 200
    assert response.json() == "Криминальное чтиво, 1994"


def test_wrong_get_film():
    client = TestClient(app)
    response = client.get("/films/666")
    assert response.status_code == 404
    assert response.json() == {'detail': 'Такого фильма не существует'}

def test_search_films():
    client = TestClient(app)
    response = client.get("/films/search?word=клуб")
    assert response.status_code == 200
    assert response.json() == ["Бойцовский клуб, 1999"]



def test_wrong_search_films():
    client = TestClient(app)
    response = client.get("/films/search?word=fufu")
    assert response.status_code == 200
    assert response.json() == []
