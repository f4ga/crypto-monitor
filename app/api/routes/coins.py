from fastapi import APIRouter
from app.core.redis_client import get_redis
from app.core.config import settings

router = APIRouter()

@router.get("/api/coins")
async def get_coins():
    redis = await get_redis()
    prices = await redis.hgetall(settings.CURRENT_PRICES_KEY)
    
    coins_info = {
        "btc": {"name": "Bitcoin", "color": "#F7931A"},
        "eth": {"name": "Ethereum", "color": "#627EEA"},
        "sol": {"name": "Solana", "color": "#14F195"},
        "ada": {"name": "Cardano", "color": "#0033AD"},
        "doge": {"name": "Dogecoin", "color": "#C2A633"}
    }
    
    result = []
    for symbol, price in prices.items():
        info = coins_info.get(symbol, {"name": symbol.upper(), "color": "#888888"})
        result.append({
            "symbol": symbol,
            "name": info["name"],
            "price": float(price),
            "color": info["color"]
        })
    
    return result
