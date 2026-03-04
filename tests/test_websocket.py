import pytest
from fastapi.testclient import TestClient
from app.main import app


def test_websocket_connection():
    client = TestClient(app)
    with client.websocket_connect("/ws/btc") as websocket:
        data = websocket.receive_json()
        assert data["type"] == "history"
        assert "data" in data
        websocket.send_text("ping")  # опционально
