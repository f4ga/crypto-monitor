import pytest
from unittest.mock import AsyncMock, patch
from app.services.price_generator import generate_prices


@pytest.mark.asyncio
async def test_generate_prices():
    # Мокаем fetch_prices_from_binance, чтобы возвращала тестовые цены
    with patch("app.services.price_generator.fetch_prices_from_binance") as mock_fetch:
        mock_fetch.return_value = {"btc": 50000.0, "eth": 3000.0}

        with patch("app.services.price_generator.get_redis") as mock_get_redis:
            mock_redis = AsyncMock()
            mock_get_redis.return_value = mock_redis

            await generate_prices()

            # Проверяем, что hset вызывался хотя бы раз
            mock_redis.hset.assert_called()
            mock_redis.xadd.assert_called_once()
