from fastapi.testclient import TestClient
from block_5 import exam_block_5

def test_wardrobe_num():
    client = TestClient(exam_block_5.app)
    response = client.get("/num/2")
    assert response.status_code == 200
    assert response.json() == {"num_id": 2, "color": "Серый"}


def test_wrong_wardrobe_num():
    client = TestClient(exam_block_5.app)
    response = client.get("/num/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Номерок не найден"}


def test_abc_wardrobe_num():
    client = TestClient(exam_block_5.app)
    response = client.get("/num/abc")
    assert response.status_code == 422


def test_color():
    client = TestClient(exam_block_5.app)
    response = client.get("/color?color=Серый")
    assert response.status_code == 200
    assert response.json() == {"color": ["Серый"]}


def test_empty_color():     #создаем тест-функцию
    # Создаём тестового клиента для приложения app из импортированного файла
    client = TestClient(exam_block_5.app)   # клиент вызывает приложение в памяти, без запуска сервера и сети
    response = client.get("/color?color=Розовый")   #запрос GET по маршруту "/color с query-параметром ?color=Розовый"
    assert response.status_code == 200      #если все сходится тогда код 200, если не сошлось -> ошибка
    assert response.json() == {"color": []}     # и проверяем вывод. у нас в формате json()