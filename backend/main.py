from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


habits_db = [
    {"id": 1, "title": "Выпить 2л воды", "completed": False},
    {"id": 2, "title": "Сделать зарядку", "completed": True}
]

class Habit(BaseModel):
    title: str

@app.get("/api/habits")
def get_habits():
    return habits_db

@app.post("/api/habits")
# def create_habit(habit: Habit):
    new_habit = {"id": len(habits_db) + 1, "title": habit.title, "completed": False}
    habits_db.append(new_habit)
    return new_habit
