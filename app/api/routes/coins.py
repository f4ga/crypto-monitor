from fastapi import APIRouter
from app.core.redis_client import get_redis
from app.core.config import settings
from app.services.price_generator import COINS  # импортируем словарь

router = APIRouter()


@router.get("/api/coins")
async def get_coins():
    redis = await get_redis()
    prices = await redis.hgetall(settings.CURRENT_PRICES_KEY)

    result = []
    for symbol, info in COINS.items():
        price_str = prices.get(symbol, "0")
        try:
            price = float(price_str)
        except:
            price = 0.0
        result.append(
            {
                "symbol": symbol,
                "name": info["name"],
                "price": price,
                "color": info["color"],
            }
        )

    return result
