from fastapi import FastAPI, Request

app = FastAPI()



@app.middleware("http")
async def add_header(request: Request, call_next):
    # конверт: каждый запрос проходит здесь ДО своей функции
    print(request.url)
    print("1. Конверт: запрос пришел")
    response = await call_next(request) #это полка, на которую пришёл ГОТОВЫЙ ответ от моего эндпоинта
    # здесь конверт видит ГОТОВЫЙ ответ
    print("3. Конверт: ответ готов, дописываю заголовок")
    response.headers["X-School"] = "FastAPI"
    response.headers["X-Film"] = "blade runner"
    return response

@app.get("/hello")
async def hello():
    print("2. Функция: Работает первый эндпоинт")
    return {"message": "Привет"}

@app.get("/bye")
async def bye():
    print("2. Функция: Работает второй эндпоинт")
    return {"message": "Пока"}