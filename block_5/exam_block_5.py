from fastapi import FastAPI, HTTPException

app = FastAPI()

wardrobe={
    1: "Оливковый",
    2: "Серый",
    3: "Желтый",
    4: "голубой",
    5: "черный",
}

@app.get("/num/{num_id}")
async def wardrobe_num(num_id: int):
    if num_id not in wardrobe:
        raise HTTPException(status_code=404, detail="Номерок не найден")
    return {"num_id":num_id, "color":wardrobe[num_id]}


@app.get("/color")
async def wardrobe_color(color: str):
    found_stuff = []
    if color in wardrobe.values():
        found_stuff.append(color)
        return {"color": found_stuff}
    return {"color":found_stuff}



