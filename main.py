from fastapi import FastAPI
app = FastAPI()


@app.get("/post/{post_id}")
async def post(post_id: int):
    views = post_id * 2
    return {"post_id": post_id, "views": views}


@app.get("/search")
async def search(word: str, limit: int = 10 ):
    return {"word": word, "limit": limit}


#
# @app.get("/")
# async def hello():
#     return {"message": "Привет, FastAPI!"}
#
# @app.get("/about")
# async def about():
#     return {"course": "FastAPI", "level": "junior+"}
#
# @app.get("/contact")
# async def contact():
#     return {"ok": True, "count": 3}
#
# @app.get("/user/{user_id}")
# async def get_user(user_id: int):
#     return {"user_id": user_id}
#
# #lang = query-параметр. Необязательный, тк есть дефолт
# @app.get("/users/{item}/{review}")
# async def get_user(item: int, review: int, lang: str = "ru"):
#     return {"item": item, "review": review, "lang": lang}
#
# #lang = query-параметр. Обязательный, тк нет дефолта
# @app.get("/user/{item}/{review}")
# async def get_user(item: int, review: int, lang: str):
#     return {"item": item, "review": review, "lang": lang}