from fastapi import FastAPI
from router.menu_router import router as menu_router


app = FastAPI()


app.include_router(menu_router, prefix="/menu" ,tags=["menu"])