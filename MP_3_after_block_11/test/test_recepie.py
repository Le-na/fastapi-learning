import os

from requests import session

os.environ["DATABASE_URL"] = "postgresql+psycopg2://elena:fastapi123@localhost/recepies_test"

import pytest
from fastapi.testclient import TestClient
from main import app
from data.data import Base as RecepieBase, engine as engine_recepie


@pytest.fixture(autouse=True)
def reset_database():
        RecepieBase.metadata.drop_all(engine_recepie)
        RecepieBase.metadata.create_all(engine_recepie)
        yield

@pytest.fixture()
def client():
    return TestClient(app)

@pytest.fixture()
def user_token(client):
    client.post("/auth/register", json={"username":"Chocolate bear", "password":"Christopher_Turk_loves_sweets"})
    login = client.post("/auth/login", json={"username":"Chocolate bear", "password":"Christopher_Turk_loves_sweets"})
    token = login.json()["access_token"]
    return token


# тест проверка регистрации
def test_register_user(client):
    resp = client.post("/auth/register", json={"username":"Chocolate bear", "password":"Christopher_Turk_loves_sweets"})
    assert resp.status_code == 201
    assert resp.json() == {"id": 1, "username": "Chocolate bear"}


# тест короткое имя при регистрации
def test_register_short_name(client):
    resp = client.post("/auth/register", json={"username": "x", "password": "Christopher_Turk_loves_sweets"})
    assert resp.status_code == 422

# тест неверный логин
def test_login_user(client):
    client.post("/auth/register", json={"username": "Chocolate bear", "password": "Christopher_Turk_loves_sweets"})
    resp = client.post("/auth/login", json={"username": "Chocolate bears", "password": "Christopher_Turk_loves_sweets"})
    assert resp.status_code == 401
    assert resp.json() == {"detail": "Неверный логин"}


# тест неверный пароль
def test_password_user(client):
    client.post("/auth/register", json={"username": "Chocolate bear", "password": "Christopher_Turk_loves_sweets"})
    resp = client.post("/auth/login", json={"username": "Chocolate bear", "password": "Christopher_Turk_likes_sweets"})
    assert resp.status_code == 401
    assert resp.json() == {"detail": "Неверный пароль"}


# путь без токена
def test_recipes_no_token(client):
    resp = client.post("/recipes", json={"title": "x", "category": "x",
        "description": "x", "ingredients": "x", "haw_make_it": "x"})
    assert resp.status_code == 401
    assert resp.json() == {"detail": "Нужен токен"}



#тест get - все рецепты
def test_get_list_recipes(client):
    resp = client.get("/recipes")
    assert resp.status_code == 200
    assert resp.json() == []


#тест поиск по слову - правильное слово
def test_search_recipes(client, user_token):
    created1=client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                  "category": "Супы", "description": "Наваристый, с пампушками",
                                  "ingredients": "свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить 1,5 часа на малом огне"})
    created2=client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ на курице",
                                  "category": "Супы",
                                  "description": "Лёгкий, но наваристый — куриный бульон вместо "
                                                 "говядины", "ingredients": "куриные бёдра 500 г,"
                                                " свекла 2 шт., капуста 300 г, картофель 3 шт.,"
                                                "морковь 1 шт., лук 1 шт., томатная паста 2 ст.л., "
                                                "чеснок 2 зубчика, лавровый лист, соль, перец, "
                                                "лимонный сок 1 ч.л.",
                                  "haw_make_it": "Сварить бульон из курицы 40 минут, вынуть мясо."
                                                 "Свеклу натереть и потушить с томатной пастой и "
                                                 "лимонным соком 10 минут. В бульон — картофель, "
                                                 "через 10 минут капусту и зажарку с морковью и луком."
                                                 " Вернуть мясо, варить ещё 10 минут. В конце — чеснок "
                                                 "и лавровый лист, дать настояться 20 минут."}
)
    resp = client.get("/recipes/search?word=борщ")
    assert resp.status_code == 200
    assert resp.json() == [created1.json(), created2.json()]


#тест поиск по слову - ошибочное слово
def test_search_wrong_recipes(client, user_token):
    created1 = client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                  "category": "Супы", "description": "Наваристый, с пампушками",
                                  "ingredients": "свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.get("/recipes/search?word=медовик")
    assert resp.status_code == 200
    assert resp.json() == []



#тест поск по id ошибочный
def test_detail_recipe_(client, user_token):
    created1 = client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                  "category": "Супы", "description": "Наваристый, с пампушками",
                                  "ingredients": "свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.get("/recipes/1")
    assert resp.status_code == 200
    assert resp.json() == created1.json()



#тест поск по id правильный
def test_detail_recipe_not_found(client, user_token):
    created1 = client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                  "category": "Супы", "description": "Наваристый, с пампушками",
                                  "ingredients": "свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.get("/recipes/1111211111")
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Рецепт не найден"}




#текст проверка patсh правильное
def test_get_change_recipes(client, user_token):
    created1 = client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                  "category": "Супы", "description": "Наваристый, с пампушками",
                                  "ingredients": "свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.patch("/recipes/1", headers={"Authorization": user_token}, json={"title": "Борщ на курице",
                                  "category": "Супы", "description": "Наваристый, с овощами",
                                  "ingredients": "куриная грудка, свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить грудку куриную 40 минут на малом огне, "
                                                 "потушить овощи и добавить в суп. варить еще 5 минут"})
    patch_data = {"title": "Борщ на курице",
                    "category": "Супы", "description": "Наваристый, с овощами",
                    "ingredients": "куриная грудка, свекла, капуста, картофель, морковь",
                    "haw_make_it": "Варить грудку куриную 40 минут на малом огне, "
                    "потушить овощи и добавить в суп. варить еще 5 минут"}
    assert resp.status_code == 200
    expected = created1.json()
    for key, value in patch_data.items():
        expected[key] = value
    assert resp.json() == expected


#текст проверка patсh - один пользователь создает а другой пытается изменить
def test_change_other_user_recipe(client, user_token):
    # user1 создает рецепт
    created1 = client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                                                                    "category": "Супы",
                                                                                    "description": "Наваристый, с пампушками",
                                                                                    "ingredients": "свекла, капуста, картофель, морковь",
                                                                                    "haw_make_it": "Варить 1,5 часа на малом огне"})
    # user2 логинется, получает токен для доступа
    client.post("/auth/register", json={"username": "Second bear", "password": "second-bear-2026"})
    login2 = client.post("/auth/login", json={"username": "Second bear", "password": "second-bear-2026"})
    token2 = login2.json()["access_token"]
    # user2пытается изменить рецепт первого user
    resp = client.patch("/recipes/1", headers={"Authorization": token2}, json={"title": "Борщ на курице",
                                                                                   "category": "Супы",
                                                                                   "description": "Наваристый, с овощами",
                                                                                   "ingredients": "куриная грудка, свекла, капуста, картофель, морковь",
                                                                                   "haw_make_it": "Варить грудку куриную 40 минут на малом огне, "
                                                                                                  "потушить овощи и добавить в суп. варить еще 5 минут"})
    assert resp.status_code == 403
    assert resp.json() == {"detail": "Это не ваш рецепт"}







#текст проверка patсh ошибочный id
def test_change_recipes_wrong_id(client, user_token):
    created1 = client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                                                                    "category": "Супы",
                                                                                    "description": "Наваристый, с пампушками",
                                                                                    "ingredients": "свекла, капуста, картофель, морковь",
                                                                                    "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.patch("/recipes/150", headers={"Authorization": user_token}, json={"title": "Борщ на курице",
                                                                                   "category": "Супы",
                                                                                   "description": "Наваристый, с овощами",
                                                                                   "ingredients": "куриная грудка, свекла, капуста, картофель, морковь",
                                                                                   "haw_make_it": "Варить грудку куриную 40 минут на малом огне, "
                                                                                                  "потушить овощи и добавить в суп. варить еще 5 минут"})
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Рецепт не найден"}



#текст проверка patсh ошибочный token
def test_change_recipes_wrong_token(client, user_token):
    created1 = client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                                                                    "category": "Супы",
                                                                                    "description": "Наваристый, с пампушками",
                                                                                    "ingredients": "свекла, капуста, картофель, морковь",
                                                                                    "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.patch("/recipes/1", headers={"Authorization": "wrong-token-123"},
                       json={"title": "Борщ на курином бульоне", "category": "Супы", "description": "Наваристый, с курицей",
                             "ingredients": "куриная грудка, свекла, капуста, картофель, морковь",
                             "haw_make_it": "Куриную грудку арить 40 минут на малом огне, потушить овощи и по готовности грудки добавить в суп, "
                                            "варить 5 минут"})
    assert resp.status_code == 401
    assert resp.json() == {"detail": "Нужен токен"}




#тест delete правильный
def test_delete_recipe(client, user_token):
    created1=client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                  "category": "Супы", "description": "Наваристый, с пампушками",
                                  "ingredients": "свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.delete("/recipes/1", headers={"Authorization": user_token})
    assert resp.status_code == 204


#тест delete ошибочного id
def test_delete_wrong_id(client, user_token):
    created1=client.post("/recipes", headers={"Authorization": user_token}, json={"title": "Борщ классический",
                                  "category": "Супы", "description": "Наваристый, с пампушками",
                                  "ingredients": "свекла, капуста, картофель, морковь",
                                  "haw_make_it": "Варить 1,5 часа на малом огне"})
    resp = client.delete("/recipes/4923", headers={"Authorization": user_token})
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Рецепт не найден"}


