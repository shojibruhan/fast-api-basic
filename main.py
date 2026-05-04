from fastapi import FastAPI
from schema import Course

app= FastAPI()


@app.get("/")
def home():
    return {
        "message": "Heeello world"
    }

@app.get("/items/{item_id}")
def item(item_id: int, q: str | None = None):
    return {
        "Items" : item_id,
        "q": q
    }

@app.post("/course")
def course_post(test: Course):
    return {
        "test": test
    }