from fastapi import FastAPI

app = FastAPI()

def discount(a: int, b: int) -> int:
    return a - (a * (b/100))

def test_discount():
    assert discount(100, 10) == 90
    assert discount(200, 10) == 180
    assert discount(300, 30) == 210



