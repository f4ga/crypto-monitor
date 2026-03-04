import pytest
from unittest.mock import AsyncMock, patch
from app.services.price_generator import generate_prices

@pytest.mark.asyncio
async def test_generate_prices():
    with patch('app.services.price_generator.get_redis') as mock_get_redis:
        mock_redis = AsyncMock()
        mock_get_redis.return_value = mock_redis
        await generate_prices()
        mock_redis.hset.assert_called_once()
        mock_redis.xadd.assert_called_once()
