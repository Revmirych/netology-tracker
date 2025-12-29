from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, tasks, categories, analytics
from app.database import engine, Base
from sqlalchemy import text

app = FastAPI()

# Настройки CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost", "http://localhost:80", "http://127.0.0.1", "http://127.0.0.1:80"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Создание таблиц при запуске приложения
@app.on_event("startup")
def startup_event():
    # Создание всех таблиц
    Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(tasks.router)
app.include_router(categories.router)
app.include_router(analytics.router)
