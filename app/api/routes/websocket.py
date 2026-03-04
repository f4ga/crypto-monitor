from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.core.redis_client import get_redis
from app.core.config import settings
from app.api.dependencies import active_connections
import asyncio

router = APIRouter()


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    print("🔌 Новое WebSocket подключение")
    await websocket.accept()
    print("✅ Подключение принято")
    active_connections.add(websocket)

    try:
        redis = await get_redis()
        print("📦 Redis клиент получен")

        # Получаем историю
        history = await redis.xrevrange(
            settings.PRICE_STREAM_KEY, count=settings.MAX_STREAM_LEN
        )
        print(f"📊 Получено записей из истории: {len(history)}")

        prices = []
        for _, data in reversed(history):
            prices.append(
                {
                    "timestamp": int(data["timestamp"]),
                    "btc": float(data["btc"]),
                    "eth": float(data["eth"]),
                }
            )

        # Отправляем историю
        await websocket.send_json({"type": "history", "data": prices})
        print("📤 История отправлена клиенту")

        # Ждём сообщения от клиента (чтобы держать соединение открытым)

        while True:
            await asyncio.sleep(1)  # просто держим соединение открытым
    except WebSocketDisconnect:
        print("🔴 Клиент отключился (WebSocketDisconnect)")
        active_connections.discard(websocket)
    except Exception as e:
        print(f"🔥 Ошибка в WebSocket: {e}")
        active_connections.discard(websocket)
