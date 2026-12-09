import pathlib

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from routes.books_router import router as b
from routes.review_router import router as r


app = FastAPI()

app.include_router(b)
app.include_router(r)

# сайт: ретро-марки — http://127.0.0.1:8000/
@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def site():
    html = pathlib.Path(__file__).parent / "frontend.html"
    return html.read_text(encoding="utf-8")

# сайт: журнал — http://127.0.0.1:8000/magazine
@app.get("/magazine", response_class=HTMLResponse, include_in_schema=False)
def site_magazine():
    html = pathlib.Path(__file__).parent / "magazine.html"
    return html.read_text(encoding="utf-8")
