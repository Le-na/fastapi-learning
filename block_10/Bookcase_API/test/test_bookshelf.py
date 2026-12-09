import os
os.environ["DATABASE_URL"] = "postgresql+psycopg2://elena:fastapi123@localhost/bookcase_db_test"

from data.books_API import Base as BooksBase, engine as books_engine
from data.reviews_API import Base as ReviewsBase, engine as reviews_engine

import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture(autouse=True)
def clean_db():
    for base, eng in [(BooksBase, books_engine), (ReviewsBase, reviews_engine)]:
        base.metadata.drop_all(eng)
        base.metadata.create_all(eng)
    yield

@pytest.fixture()
def client():
    return TestClient(app)



def test_all_books(client):
    resp = client.get("/books")
    assert resp.status_code == 200
    assert resp.json() == []



# тест на корректность добавления данных
def test_create_book(client):
    resp = client.post("/books", json={"author":"РосФото", "title":"нормкор", "price":600})
    assert resp.status_code == 201
    assert resp.json() == {"id": 1, "author":"РосФото", "title":"нормкор", "price":600}


def test_one_book(client):
    client.post("/books", json={"id": 1, "author":"РосФото", "title":"нормкор", "price":600})
    resp = client.get("/books/1")
    assert resp.status_code == 200
    assert resp.json() == {"id": 1, "author":"РосФото", "title":"нормкор", "price":600}


def test_wrong_one_book(client):
    resp = client.get("/books/1201002")
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Такой книги не существует"}


def test_search_book(client):
    client.post("/books", json={"id": 1, "author":"РосФото", "title":"нормкор", "price":600})
    resp = client.get("/books/search/норм")
    assert resp.status_code == 200
    assert resp.json() == [{"id": 1, "author":"РосФото", "title":"нормкор", "price":600}]


def test_empty_search_book(client):
    resp = client.get("/books/search/слизень")
    assert resp.status_code == 200
    assert resp.json() == []


def test_create_review(client):
    resp = client.post("/reviews", json={"id": 1, "reader": "Борис",
                "text": "нравится PostreSQL, слежу за обновлениями (:", "rating": 5})
    assert resp.status_code == 201
    assert resp.json() == {"id": 1, "reader": "Борис",
                "text": "нравится PostreSQL, слежу за обновлениями (:", "rating": 5}

def test_wrong_create_review(client):
    resp = client.post("/reviews", json={"id": 1, "reader": "Борис",
                "text": "нравится PostreSQL, слежу за обновлениями (:", "rating": 10})
    assert resp.status_code == 422





