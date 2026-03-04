import json
import random
import time
from app.core.redis_client import get_redis
from app.core.config import settings
# Импортируем active_connections внутри функции, чтобы избежать циклического импорта

async def generate_prices():
    redis = await get_redis()
    btc_price = round(random.uniform(30000, 50000), 2)
    eth_price = round(random.uniform(2000, 3500), 2)
    timestamp = int(time.time() * 1000)

    await redis.hset(settings.CURRENT_PRICES_KEY, mapping={"btc": btc_price, "eth": eth_price})
    await redis.xadd(
        settings.PRICE_STREAM_KEY,
        {"timestamp": timestamp, "btc": btc_price, "eth": eth_price},
        maxlen=settings.MAX_STREAM_LEN
    )

    message = json.dumps({"timestamp": timestamp, "btc": btc_price, "eth": eth_price})

    # Рассылка активным соединениям
    from app.api.dependencies import active_connections
    for connection in active_connections.copy():
        try:
            await connection.send_text(message)
        except Exception:
            active_connections.discard(connection)
