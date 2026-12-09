# КНИЖНАЯ ПОЛКА (Bookcase API)

Учебный мини-проект MP-2 курса FastAPI: API книжного каталога с отзывами читателей.
Стек: FastAPI + SQLAlchemy + PostgreSQL. Данные живут в PostgreSQL, тесты — в отдельной тестовой базе.

## Структура проекта

```
Bookcase_API/
├── main.py                  # сборка приложения: app, роутеры, отдача сайтов
├── routes/
│   ├── books_router.py      # пути книг (tags=["books"])
│   └── review_router.py    # пути отзывов (tags=["reviews"])
├── data/
│   ├── books_API.py        # ORM-модель Bookcase, BookIN/BookOUT, логика
│   └── reviews_API.py      # ORM-модель Review, ReviewIN/ReviewOUT, логика
├── test/
│   └── test_bookshelf.py   # 8 тестов (pytest + TestClient)
├── conftest.py
├── frontend.html           # сайт «ретро-марки»
├── magazine.html           # сайт «журнал»
└── README.md
```

## Эндпоинты

| Метод | Путь | Код успеха | Что делает |
|-------|------|-----------|------------|
| GET | /books | 200 | список всех книг |
| POST | /books | 201 | добавить книгу (тело: author, title, price, promo — опционально) |
| GET | /books/{book_id} | 200 / 404 | одна книга |
| PUT | /books/{book_id} | 200 / 404 | изменить книгу |
| DELETE | /books/{book_id} | 204 / 404 | удалить книгу |
| GET | /books/search/{word} | 200 | поиск по подстроке в названии |
| GET | /reviews | 200 | список отзывов |
| POST | /reviews | 201 | добавить отзыв (тело: reader, text ≥ 10 симв., rating 1–5, promo — опционально) |
| PUT | /reviews/{review_id} | 200 / 404 | изменить отзыв |
| DELETE | /reviews/{review_id} | 204 / 404 | удалить отзыв |

Правила валидации (Pydantic): author и title — минимум 2 символа; text — минимум 10; rating — от 1 до 5; промокод проверяется по маске. Нарушители получают 422.
Секретное поле promo хранится в базе, но никогда не показывается в ответах.
Несуществующая запись — 404 с текстом ошибки.

## Сайты

Приложение раздаёт два сайта (HTMLResponse, same origin — CORS не нужен):

- http://127.0.0.1:8000/ — «ретро-марки»: каждая книга — марка с номерным штемпелем
- http://127.0.0.1:8000/magazine — журнал-минимализм: редакционный каталог

Интерактивная документация: http://127.0.0.1:8000/docs — секции books и reviews.

## Запуск

1. PostgreSQL должен быть запущен, базы созданы:

```
createdb bookcase_db
createdb bookcase_db_test
```

2. Поднимить сервер:

```
fastapi dev block_10/Bookcase_API/main.py
```

3. Проверка живьём:

```
curl http://127.0.0.1:8000/books
```

Строка соединения берётся из переменной окружения DATABASE_URL
(драйвер psycopg2, учебный вариант — с дефолтом на локальную базу).

## Тесты

```
python -m pytest block_10/Bookcase_API/test/test_bookshelf.py -q
```

8 тестов: пустой список, создание (контракт 201, без промо в ответе), 404 на несуществующий id, поиск (нашли/пусто), отзывы (создание, нарушитель рейтинга).
Тесты ходят в отдельную базу bookcase_db_test (env ДО импорта приложения), фикстура чистит обе таблицы перед каждым тестом — живая база не трогается.
