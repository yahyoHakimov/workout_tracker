# FITLOG — Fitness Workout Tracker

Track workouts, exercises, and completion stats.

**Stack:** FastAPI · PostgreSQL · SQLAlchemy · JWT

## Setup

```bash
cp .env.example .env
uv venv
uv pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Docker

```bash
docker compose up --build
```

Open `http://localhost:8000`