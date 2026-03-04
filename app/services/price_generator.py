import random
import time
from app.core.redis_client import get_redis
from app.core.config import settings
from app.services.pubsub_manager import pubsub_manager

async def generate_prices():
    print("🔄 Генерация новых цен...")
    redis = await get_redis()
    
    coins = {
        "btc": round(random.uniform(30000, 50000), 2),
        "eth": round(random.uniform(2000, 3500), 2),
        "sol": round(random.uniform(80, 150), 2),
        "ada": round(random.uniform(0.3, 0.8), 4),
        "doge": round(random.uniform(0.1, 0.3), 4)
    }
    
    timestamp = int(time.time() * 1000)
    
    for coin, price in coins.items():
        await redis.hset(settings.CURRENT_PRICES_KEY, coin, price)
    
    stream_data = {"timestamp": timestamp}
    stream_data.update(coins)
    await redis.xadd(
        settings.PRICE_STREAM_KEY,
        stream_data,
        maxlen=settings.MAX_STREAM_LEN
    )
    
    await pubsub_manager.publish_price({
        "timestamp": timestamp,
        **coins
    })
