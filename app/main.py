from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.redis_client import close_redis
from app.core.scheduler import start_scheduler, shutdown_scheduler
from app.api.routes import pages, websocket

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Старт
    start_scheduler()
    yield
    # Остановка
    shutdown_scheduler()
    await close_redis()

app = FastAPI(lifespan=lifespan)

# Подключаем статические файлы (если есть)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Подключаем роутеры
app.include_router(pages.router)
app.include_router(websocket.router)
