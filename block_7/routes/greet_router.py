"""
Роутер приветствий: группа эндпоинтов со своим мини-приложением.

"""


from fastapi import APIRouter
from data.greet_module import hello, bye, welcome


router = APIRouter()

@router.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": hello(name)}

@router.get("/bye/{name}")
async def say_bye(name: str):
    return {"message": bye(name)}

@router.get("/welcome/{name}")
async def say_welcome(name: str):
    return {"message": welcome(name)}
