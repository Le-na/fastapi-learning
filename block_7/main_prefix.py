from fastapi import FastAPI
from games_router import router

app = FastAPI()

app.include_router(router, prefix="/games", tags=["games"])