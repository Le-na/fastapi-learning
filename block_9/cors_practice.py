from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


# готовый конверт из библиотеки: разрешаем фронтенду с порта 3000
app.add_middleware(     # регистрация конверта при старте(в тот же список, куда @app.middlewar кладет свой)
    CORSMiddleware,     # Сам конверт: проверяет домен просителя
    allow_origins=["http://localhost:3000"],    # список доменов с разрешение только фронтенд на порту 3000
    allow_methods=["*"],    # чужой странице разрешены все HTTP-методы
    allow_headers=["*"],    # чужая страница может потложить любые заголовки
)

@app.get("/menu")
async def menu():
    return {"dishes": ["Дранники", "Красная рыба"]}