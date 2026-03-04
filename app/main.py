from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.core.redis_client import close_redis
from app.core.scheduler import start_scheduler, shutdown_scheduler
from app.services.pubsub_manager import pubsub_manager
from app.services.price_generator import load_historical_data  # импорт функции
from app.api.routes import pages, websocket, coins


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Загрузка исторических данных при старте (если нужно)
    await load_historical_data()
    # Старт планировщика
    start_scheduler()
    # Запуск слушателя Pub/Sub
    import asyncio

    asyncio.create_task(pubsub_manager.start_listening())
    yield
    # Остановка
    shutdown_scheduler()
    await close_redis()


app = FastAPI(lifespan=lifespan, title="Crypto Monitor", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(pages.router)
app.include_router(websocket.router)
app.include_router(coins.router)
