import pytest
from fastapi.testclient import TestClient
from block_7.main import app


@pytest.fixture()
def client():
    return TestClient(app)

def test_say_hello(client):
    resp = client.get("/hello/Elena")
    assert resp.status_code == 200
    assert resp.json() == {"message": "Привет, Elena"}


def test_say_bye(client):
    resp = client.get("/bye/Elena")
    assert resp.status_code == 200
    assert resp.json() == {"message": "Пока, Elena"}


def test_say_welcome(client):
    resp = client.get("/welcome/Elena")
    assert resp.status_code == 200
    assert resp.json() == {"message": "Добро пожаловать, Elena"}




def test_say_movie(client):
    resp = client.get("/movie/1")
    assert resp.status_code == 200
    assert resp.json() == {"message": "Матрица",}

def test_wrong_id_movie(client):
    resp = client.get("/movie/999")
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Фильм не найден"}


def test_search_movie(client):
    resp = client.get("/movie/search/ущий")
    assert resp.status_code == 200
    assert resp.json() == {'message': ['Бегущий по лезвию']}


def test_wrong_search_movie(client):
    resp = client.get("/movie/search/vvvv")
    assert resp.status_code == 200
    assert resp.json() == {'message': []}

