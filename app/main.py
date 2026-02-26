from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.core.database import Base, engine
from app.modules.auth.router import router as auth_router
from app.modules.auth.models import User
from app.modules.exercises.router import router as exercises_router
from app.modules.exercises.models import Exercise
from app.modules.workouts.router import router as workouts_router
from app.modules.workouts.models import Workout, WorkoutExercise
from app.modules.reports.router import router as reports_router

app = FastAPI(title = "Workout schedules")

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(exercises_router)
app.include_router(workouts_router)
app.include_router(reports_router)

@app.get("/", response_class=HTMLResponse)
def serve_client():
    with open("client/index.html", "r") as f:
        return HTMLResponse(f.read())