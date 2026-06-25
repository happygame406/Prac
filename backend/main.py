from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
import os

from app.core.database import engine
from app import models
from app.routers import auth, games, orders

# Автоматическое создание папок
os.makedirs("../static/images", exist_ok=True)
os.makedirs("../uploads", exist_ok=True)

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="GameStore - Экзамен ПМ.01")

# Монтируем статические файлы
app.mount("/static", StaticFiles(directory="../static"), name="static")
app.mount("/uploads", StaticFiles(directory="../uploads"), name="uploads")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(games.router, prefix="/games", tags=["games"])
app.include_router(orders.router, tags=["orders"])

@app.get("/")
def root():
    return {"message": "GameStore API успешно запущен!"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)