from fastapi.testclient import TestClient
from MP_1_after_block_7.main import app



def test_router_id():
    client = TestClient(app)
    response = client.get(f"/menu/5")
    assert response.status_code == 200
    assert response.json() == {"message":{"name":"Джин","price":300}}


def test_wrong_router_id():
    client = TestClient(app)
    response = client.get(f"/menu/999")
    assert response.status_code == 404
    assert response.json() == {"detail":"Такого напитка нет"}


def test_router_str():
    client = TestClient(app)
    response = client.get("/menu/search/Бр")
    assert response.status_code == 200
    assert response.json()["message"] == [{"name":"Бренди","price":300}]


def test_wrong_router_str():
        client = TestClient(app)
        response = client.get("/menu/search/Комбуча")
        assert response.json()["message"] == []


def test_users():
    client = TestClient(app)
    response = client.post("/menu/users?key=xuxu123", json={
                                            "drink": "latte",
                                            "size": "medium",
                                            "client": "Anna",
                                            "promo": "SALE2026"})
    assert response.status_code == 201
    assert response.json() == {"id":1,"drink":"latte","size":"medium","client":"Anna","comment":None}


def test_users_wrong_size():
    client = TestClient(app)
    response = client.post("/menu/users", json={"drink": "latte",
                                           "size": "xxlarge",
                                           "client": "Anna",
                                           "promo": "SALE2026"})
    assert response.status_code == 422



def test_users_without_key():
    client = TestClient(app)
    response = client.post("/menu/", json={
                                            "drink": "latte",
                                            "size": "medium",
                                            "client": "Anna",
                                            "promo": "SALE2026"})
    assert response.status_code == 404


def test_users_wrong_key():
    client = TestClient(app)
    response = client.post("/menu/users?key=xuxu12", json={
                                            "drink": "latte",
                                            "size": "medium",
                                            "client": "Anna",
                                            "promo": "SALE2026"})
    assert response.status_code == 401
    assert response.json() ==  {"detail": "Такого ключа не существует"}