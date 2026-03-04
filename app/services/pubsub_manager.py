import asyncio
import json
from typing import Set
from fastapi import WebSocket
from app.core.redis_client import get_redis

class PubSubManager:
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
        self.pubsub_task = None
        
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.add(websocket)
        
    def disconnect(self, websocket: WebSocket):
        self.active_connections.discard(websocket)
        
    async def start_listening(self):
        redis = await get_redis()
        pubsub = redis.pubsub()
        await pubsub.subscribe("price_updates")
        
        async for message in pubsub.listen():
            if message["type"] == "message":
                for connection in self.active_connections.copy():
                    try:
                        await connection.send_text(message["data"])
                    except Exception:
                        self.disconnect(connection)
                        
    async def publish_price(self, data: dict):
        redis = await get_redis()
        await redis.publish("price_updates", json.dumps(data))

pubsub_manager = PubSubManager()
