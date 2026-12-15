from fastapi import FastAPI, APIRouter, Header, Depends, HTTPException

app = FastAPI()

tokens = {
    "fluflu-6767": "elena",
    "ice_cream_12": "anastasia",
    "great_fly": "lily",
}


def get_current_user(authorization: str | None = Header(default=None)):
    if authorization is None or authorization not in tokens:
        raise HTTPException(status_code=401, detail="Пришлите токен")
    return tokens[authorization]

open_router = APIRouter(
    prefix="/books",
    tags=["books"],

)

@open_router.get("/")
async def get_book():
    return {"items": ["Fyodor Dostoevsky-Devils", "Fyodor Dostoevsky-The Brothers Karamazov", ]}

close_router = APIRouter(
    prefix="/buy_book",
    tags=["buy_book"],
    dependencies=[Depends(get_current_user)],
)

@close_router.get("/")
async def buy_a_book():
    return {"book": "Fyodor Dostoevsky-Devils"}


app.include_router(open_router)
app.include_router(close_router)