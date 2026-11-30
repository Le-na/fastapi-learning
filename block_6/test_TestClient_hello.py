from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/hello")
def read_hello():
    return {"message": "Привет"}
    # return {"hello": "world"}

@app.get("/celebreting")
def read_celebreting():
    return {"message": "Worm up, grl"}



def test_hello():
    client = TestClient(app)
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Привет"}

def test_hola():
    client = TestClient(app)
    response = client.get("/hola")
    assert response.status_code == 404

def test_celebreting():
    client = TestClient(app)
    response = client.get("/celebreting")
    assert response.status_code == 200
    assert response.json() == {"message": "Worm up, grl"}