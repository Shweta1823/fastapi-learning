from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI(title="Class 1 API") ## Server

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Hello from FastAPI"}

@app.get("/hello")
def greet():
    return {"status": "ok", "message": "Yo! How are you doing"}

@app.get("/sum")
def sum_numbers(a: int, b: int):
    if not isinstance(a, int) or not isinstance(b, int):
        return {"error": "Both a and b must be integers"}
    return {"result": a + b}

# Pydantic Model for Task Creation
class TaskCreate(BaseModel):
    title: str
    done: bool = False,
    created_at: str = None
    meta: dict = {}

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    ## Save Data to Database
    return {
        "message": "Task created",
        "task": payload.model_dump(),
    }
