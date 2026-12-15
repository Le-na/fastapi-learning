from fastapi import APIRouter, Depends, FastAPI, HTTPException, Header


app = FastAPI()

tokens = {
    "elm-2026": "elena"
}

def get_current_user(authorization: str | None = Header(default=None)):
    if authorization is None or authorization  not in tokens:
        raise HTTPException(status_code=401, detail="Пришлите токен")
    return tokens[authorization]

# Открытый роутер, проверки нет
open_router = APIRouter(prefix="/catalog", tags=["catalog"])

@open_router.get("/")
async def catalog():
    return {"items": ["книга", "кофе", "сигарета"]}

# Закрытый роутер с зависимостью-проверкой юзера: dependencies=[Depends(get_current_user)]
protected_router = APIRouter(
    prefix="/cart",
    tags=["cart"],
    dependencies=[Depends(get_current_user)],
)

@protected_router.get("/")
async def cart():
    return {"cart": ["книга"]}

app.include_router(open_router)
app.include_router(protected_router)

