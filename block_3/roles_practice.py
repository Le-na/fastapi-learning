from enum import Enum   #импорт библиотеки для созд. фикс. наборов
from fastapi import FastAPI     # имспорт библиотеки fastapi


app = FastAPI()     #создание приложения

# Класс с фиксированными наборами
# все переменные -> str
# Enum разрешает использовать только admin/editor/viewer
# вместо (str, Enum) можно использовать (StrEnum)
class Role(str, Enum):
    admin = "admin"
    editor = "editor"
    viewer = "viewer"



#декоратор который регистрирует пару "путь + метод"
# создаем функцию с path-параметром (пишем этот параметр потому что му ищем соответсвие в классе Role)
@app.get("/users/{role}")
async def roles(role: Role):
    return {"role": role}