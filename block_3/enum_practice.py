"""
Enum ограничивает список СЛОВ целиком
"""


from enum import Enum
from fastapi import FastAPI


app = FastAPI()
# разнотипных значений ведёт себя непредсказуемо, поэтому ...
# слова — (str, Enum), числа — (int, Enum)
# Status(str, ... ) указывает что все аргуметы это строки
# Status( ..., Enum) указывает на то, что это фиксированный набор
# клиент выбирает одно из трёх слов — или получает отказ
class Status(str, Enum):
    new = "new"
    paid = "paid"
    shipped = "shipped"

# параметр status - это path-параметр пути
@app.get("/orders/{status}")
async def orders(status: Status):
    return {"status": status}


