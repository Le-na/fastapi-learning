from enum import Enum
from fastapi import FastAPI, Query
from typing import Annotated


app = FastAPI()


class Size(str, Enum):
    small = "small"
    medium = "medium"
    large = "large"


@app.get("/pants")
async def pants(size: Size,
                id: Annotated[int, Query(ge=0, le=8)],
                types: Annotated[str, Query(min_length=1)],
                colors: Annotated[list[str], Query(min_length=1)],
                ):
    return {"size": size, "id": id, "types": types, "colors": colors}
