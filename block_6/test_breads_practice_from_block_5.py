from fastapi import FastAPI
from fastapi.testclient import TestClient
from block_5 import breads_practice


def test_get_breads():
    client = TestClient(breads_practice.app)
    response = client.get("/breads?word=Ч")
    assert response.status_code == 200
    assert response.json()["breads"] == ["Чиабатта",]

def test_empty_breads():
    client = TestClient(breads_practice.app)
    response = client.get("/breads?word=Зефир" )
    assert response.status_code == 200
    assert response.json()["breads"] == []


def test_bread_id():
    client = TestClient(breads_practice.app)
    response = client.get("/breads/999" )
    assert response.status_code == 404
    assert response.json() == {'detail': 'Такого хлеба не существует'}



def test_bread_sbc():
    client = TestClient(breads_practice.app)
    response = client.get("/breads/abc" )
    assert response.status_code == 422
