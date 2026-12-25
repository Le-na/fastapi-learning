from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from router.new_user_router import router as  registered_new_user
from router.recepies_closed_router import close_router
from router.recepies_list_router import router as recepies_list

app = FastAPI()


app.include_router(registered_new_user, prefix="/auth")
app.include_router(recepies_list)
app.include_router(close_router)


BASE = Path(__file__).parent

@app.get("/magazine", response_class=HTMLResponse)
async def magazine_page():
    return (BASE / "magazine.html").read_text(encoding="utf-8")
