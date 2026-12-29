# Header - параметры читаются из заголовка запроса

from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

"""
Строка "Bearer elm2026" выглядит как HTTP-заголовок авторизации с 
использованием схемы Bearer Authentication 
(где elm2026 выступает в роли токена доступа).
"""
@app.get("/profile")
async def read_profile(authorization: str | None = Header(default = None)):
    # если в запросе Дефолт не прописа, тогда сервер отвечает 422 missing с loc в header
    # Дефолт влияет на то, КТО отвечает за отсутствующий заголовок
    # Header(default = None): параметр живет в заголовке Authorization
    # (default = None) - заголовок необязателен (иначе FastAPI ждал бы его и отвечал 422)
    if authorization != "Bearer elm2026":
        # сверяем строку ЦЕЛИКОМ; Bearer - слово маркер схемы: "носитель токена"
        raise HTTPException(status_code=401, detail="Нужен токен")
        # 401 Unauthorization - пропуск не предъявлен или чужой
    return {"profile": "Елена", "level": "Junior+"}

