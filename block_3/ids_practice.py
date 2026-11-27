from fastapi import FastAPI, Query  # FasAPI - приложение,
                                    # Query - правила и указангие адреса для query-параметров
from typing import Annotated    # контейнер: тип + приложение с правилами

app = FastAPI()     #создание приложения


@app.get("/products-by-ids")    #декоратор для регастрации метода + путь
#функция проверяет обязательный qyery-параметры от
# клиента к серверу используя валидацию через Annotated и составляет список(list).
# возвращает словарь со значением ids
async def products_by_ids(
  ids: Annotated[list[int], Query()],
):
    return {"ids": ids}

"""
  ids: Annotated[list[int], Query()], - если не указывать Query(), будет ошибка
  raise TypeError("Annotated[...] should be used with at least two arguments
                                    (a type and an annotation).")   
  Query() - это УКАЗАНИЕ АДРЕСА: «читай меня из query». Даже пустой Query() несёт эту команду.

- правил для параметра нет → Annotated вообще не нужен: ids: list[int]
- но список в query без указания адреса уедет в тело — а без Annotated Query не вложить
- значит для списка в query единственная правильная запись: ids: Annotated[list[int], Query()]


"""