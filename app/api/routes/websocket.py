from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.core.redis_client import get_redis
from app.core.config import settings
from app.services.pubsub_manager import pubsub_manager

router = APIRouter()


@router.websocket("/ws/{coin}")
async def websocket_endpoint(websocket: WebSocket, coin: str = "all"):
    print(f"🔌 Новое WebSocket подключение для монеты: {coin}")
    await pubsub_manager.connect(websocket)
    print("✅ Подключение принято")

    redis = await get_redis()
    print("📦 Redis клиент получен")

    try:
        # Получаем историю
        history = await redis.xrevrange(
            settings.PRICE_STREAM_KEY, count=settings.MAX_STREAM_LEN
        )
        print(f"📊 Получено записей из истории: {len(history)}")

        prices = []
        for _, data in reversed(history):
            point = {"timestamp": int(data["timestamp"])}
            if coin == "all":
                for key, value in data.items():
                    if key != "timestamp":
                        point[key] = float(value)
            else:
                point[coin] = float(data.get(coin, 0))
            prices.append(point)

        print(f"📤 Отправка истории клиенту, точек: {len(prices)}")
        await websocket.send_json({"type": "history", "data": prices})
        print("✅ История отправлена")

        # Держим соединение открытым
        while True:
            print("⏳ Ожидание сообщения от клиента...")
            message = await websocket.receive_text()
            print(f"💬 Получено сообщение: {message}")

    except WebSocketDisconnect:
        print("🔴 Клиент отключился (WebSocketDisconnect)")
        pubsub_manager.disconnect(websocket)
    except Exception as e:
        print(f"🔥 Ошибка в WebSocket: {e}")
        import traceback

        traceback.print_exc()
        pubsub_manager.disconnect(websocket)
