from fastapi import FastAPI, Depends
from typing import Annotated

app = FastAPI()

class PageParams:
    def __init__(self, page:int=1, limit:int=5, sort:str ="name"):
        self.page = page
        self.limit = limit
        self.sort = sort


@app.get("/menu")
async def get_menu(params: Annotated[PageParams, Depends(PageParams)]):
    return {"page": params.page, "limit": params.limit, "menu": ["Латте", "Капучинка"], "sort": params.sort}

@app.get("/orders")
async def get_orders(params: Annotated[PageParams, Depends(PageParams)]):
    return {"page": params.page, "limit": params.limit, "orders": ["Заказ №1"]}

