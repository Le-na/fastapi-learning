"""
Главный файл: создаёт приложение и подключает роутер.
(роутер копирует поведение app, но сам по себе не приложение)
"""

from fastapi import FastAPI

from routes.greet_movie_router import router as movie_router
from routes.greet_router import router as greet_router

app = FastAPI()


app.include_router(greet_router, tags=["greetings"])
app.include_router(movie_router, prefix="/movie", tags=["movies"])
# app.include_router(movie_router)
