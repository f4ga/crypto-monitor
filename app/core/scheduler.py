from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.services.price_generator import generate_prices
from app.core.config import settings

scheduler = AsyncIOScheduler()

def start_scheduler():
    scheduler.add_job(generate_prices, "interval", seconds=settings.PRICE_UPDATE_INTERVAL)
    scheduler.start()

def shutdown_scheduler():
    scheduler.shutdown()
