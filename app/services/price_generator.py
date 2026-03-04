import asyncio
import httpx
import random
import time
from app.core.redis_client import get_redis
from app.core.config import settings
from app.services.pubsub_manager import pubsub_manager

# Расширенный список монет (символ : { binance_symbol, name, color })
COINS = {
    "btc": {"binance": "BTCUSDT", "name": "Bitcoin", "color": "#F7931A"},
    "eth": {"binance": "ETHUSDT", "name": "Ethereum", "color": "#627EEA"},
    "sol": {"binance": "SOLUSDT", "name": "Solana", "color": "#14F195"},
    "ada": {"binance": "ADAUSDT", "name": "Cardano", "color": "#0033AD"},
    "doge": {"binance": "DOGEUSDT", "name": "Dogecoin", "color": "#C2A633"},
    "xrp": {"binance": "XRPUSDT", "name": "XRP", "color": "#23292F"},
    "dot": {"binance": "DOTUSDT", "name": "Polkadot", "color": "#E6007A"},
    "matic": {"binance": "MATICUSDT", "name": "Polygon", "color": "#8247E5"},
    "ltc": {"binance": "LTCUSDT", "name": "Litecoin", "color": "#345D9D"},
    "bch": {"binance": "BCHUSDT", "name": "Bitcoin Cash", "color": "#8DC351"},
}


async def fetch_prices_from_binance():
    """Получает цены с Binance public API"""
    symbols = [info["binance"] for info in COINS.values()]
    url = "https://api.binance.com/api/v3/ticker/price"
    params = {
        "symbols": f'[{",".join(f'"{s}"' for s in symbols)}]'
    }  # JSON array of symbols

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            # Преобразуем в формат {symbol: price}
            prices = {}
            for item in data:
                symbol = item["symbol"]
                # Ищем соответствующий ключ в COINS
                for key, info in COINS.items():
                    if info["binance"] == symbol:
                        prices[key] = float(item["price"])
                        break
            return prices
        except Exception as e:
            print(f"Ошибка Binance API: {e}")
            return None


def generate_mock_prices():
    """Запасные мок-данные"""
    return {sym: round(random.uniform(1, 50000), 2) for sym in COINS}


async def generate_prices():
    """Фоновая задача: получает цены, сохраняет в Redis, публикует"""
    print("🔄 Получение цен...")
    redis = await get_redis()

    # Пытаемся получить реальные цены, при ошибке используем мок
    prices = await fetch_prices_from_binance()
    if not prices:
        print("⚠️ Используем мок-данные")
        prices = generate_mock_prices()

    timestamp = int(time.time() * 1000)

    # Сохраняем в хеш
    for sym, price in prices.items():
        await redis.hset(settings.CURRENT_PRICES_KEY, sym, str(price))

    # Сохраняем в Stream
    stream_data = {"timestamp": timestamp}
    stream_data.update(prices)
    await redis.xadd(
        settings.PRICE_STREAM_KEY, stream_data, maxlen=settings.MAX_STREAM_LEN
    )

    # Публикуем
    await pubsub_manager.publish_price(stream_data)


async def load_historical_data():
    """Загружает исторические данные при первом запуске (заглушка)"""
    redis = await get_redis()
    count = await redis.xlen(settings.PRICE_STREAM_KEY)
    if count > 0:
        print(f"Исторические данные уже есть ({count} записей), пропускаем загрузку")
        return

    print("Загрузка исторических данных (мок)...")
    # Генерируем 24 записи с интервалом в 1 час (для демонстрации)
    now = int(time.time() * 1000)
    hour_ms = 60 * 60 * 1000
    mock_prices = generate_mock_prices()  # используем функцию генерации мок-цен

    for i in range(24):
        timestamp = now - (23 - i) * hour_ms  # от старых к новым
        # Добавляем небольшие случайные колебания
        stream_data = {"timestamp": timestamp}
        for sym in COINS:
            variation = random.uniform(-0.05, 0.05)  # ±5%
            stream_data[sym] = mock_prices[sym] * (1 + variation)
        await redis.xadd(
            settings.PRICE_STREAM_KEY, stream_data, maxlen=settings.MAX_STREAM_LEN
        )

    print("✅ Исторические данные загружены")
