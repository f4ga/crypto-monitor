# 🚀 CryptoVision — мониторинг криптовалют в реальном времени

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Redis](https://img.shields.io/badge/Redis-7.2-red?logo=redis&logoColor=white)](https://redis.io)
[![WebSocket](https://img.shields.io/badge/WebSocket-实时-4A90E2?logo=socket.io&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)
[![Chart.js](https://img.shields.io/badge/Chart.js-4.4.0-FF6384?logo=chart.js&logoColor=white)](https://www.chartjs.org)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.4.0-06B6D4?logo=tailwindcss&logoColor=white)](https://tailwindcss.com)
[![Alpine.js](https://img.shields.io/badge/Alpine.js-3.14.0-8BC0D0?logo=alpinedotjs&logoColor=white)](https://alpinejs.dev)

**CryptoVision** — это высокопроизводительное веб-приложение для отслеживания цен криптовалют в реальном времени. Проект построен на **FastAPI** + **Redis** (Pub/Sub и Streams) с использованием **WebSocket** для мгновенной доставки обновлений. Интерфейс выполнен на **Tailwind CSS** и **Alpine.js**, графики строятся с помощью **Chart.js**. Поддерживаются светлая и тёмная темы, кэширование истории на клиенте и адаптивная вёрстка.

![Интерфейс приложения](https://via.placeholder.com/800x400?text=CryptoVision+Dashboard)

## ✨ Основные возможности

- 📈 **Живой график** цен (обновление каждые 10 секунд).
- 🔄 **Масштабируемая архитектура**: Redis Pub/Sub обеспечивает доставку обновлений всем подключённым клиентам.
- 💾 **Redis Streams** для хранения последних 100 значений каждой монеты.
- 🌗 **Переключение светлой/тёмной темы** с сохранением выбора в `localStorage`.
- 🪙 **Поддержка 10 криптовалют**: BTC, ETH, SOL, ADA, DOGE, XRP, DOT, MATIC, LTC, BCH.
- 📱 **Адаптивный дизайн** (мобильные устройства, планшеты, десктопы).
- ⚡ **Кэширование исторических данных** на клиенте — мгновенная загрузка при повторных визитах.
- 🧪 **Модульные тесты** с использованием `pytest` и `pytest-asyncio`.

## 🛠 Технологический стек

| Компонент          | Технология                                                                 |
|-------------------|----------------------------------------------------------------------------|
| **Бэкенд**        | [FastAPI](https://fastapi.tiangolo.com) + [Uvicorn](https://www.uvicorn.org) |
| **База данных**   | [Redis](https://redis.io) (асинхронный клиент `redis-py`)                  |
| **Планировщик**   | [APScheduler](https://apscheduler.readthedocs.io)                          |
| **Веб-сокеты**    | Встроенные в FastAPI + Redis Pub/Sub                                       |
| **Фронтенд**      | [Tailwind CSS](https://tailwindcss.com), [Alpine.js](https://alpinejs.dev) |
| **Графики**       | [Chart.js](https://www.chartjs.org)                                        |
| **Тестирование**  | [pytest](https://pytest.org), `pytest-asyncio`                             |

## 🚀 Быстрый старт

### Предварительные требования
- Docker (для запуска Redis) или локальный Redis
- Python 3.13+
- pip (или poetry)

### 1️⃣ Клонирование репозитория
```bash
git clone https://github.com/f4ga/crypto-monitor.git
cd crypto-monitor
2️⃣ Запуск Redis
bash

docker run -d --name redis-crypto -p 6379:6379 redis:alpine

или через docker-compose (если есть файл docker-compose.yml):
bash

docker-compose up -d

3️⃣ Установка зависимостей
bash

python -m venv .venv
source .venv/bin/activate      # Linux / Mac
# .venv\Scripts\activate       # Windows
pip install -r requirements.txt

4️⃣ Запуск сервера
bash

uvicorn app.main:app --reload

После запуска откройте браузер и перейдите по адресу: http://127.0.0.1:8000
📖 Использование

    На главной странице отображаются карточки с текущими ценами для первых пяти монет (можно изменить в коде).

    В правом верхнем углу находится переключатель темы (🌙 / ☀️) и селектор выбора монеты.

    График отображает динамику цены выбранной монеты за последние 24 часа (по умолчанию).

    Переключение между временными интервалами (1ч, 24ч, 7д) меняет количество отображаемых точек.

    При отключении WebSocket клиент автоматически переподключается каждые 3 секунды.

📡 API Endpoints
GET /

Главная страница (HTML).
GET /api/coins

Возвращает список всех доступных монет с текущими ценами, названиями и цветами.

Пример ответа:
json

[
  {"symbol": "btc", "name": "Bitcoin", "price": 45000.12, "color": "#F7931A"},
  {"symbol": "eth", "name": "Ethereum", "price": 3200.45, "color": "#627EEA"}
]

WebSocket /ws/{coin}

Подключение к WebSocket для получения обновлений по выбранной монете. Первое сообщение содержит историю (type: "history"), последующие — реальные обновления цен.

Пример сообщения с историей:
json

{
  "type": "history",
  "data": [
    {"timestamp": 1712345678901, "btc": 45123.45},
    {"timestamp": 1712345778901, "btc": 45234.56}
  ]
}

Пример обновления цены:
json

{
  "timestamp": 1712345878901,
  "btc": 45345.67,
  "eth": 3245.78,
  "sol": 145.23
}

🧪 Тестирование
bash

pytest tests/ -v

🗂 Структура проекта
text

crypto-monitor/
├── app/
│   ├── main.py                 # точка входа FastAPI
│   ├── core/                    # конфигурация, Redis, планировщик
│   │   ├── config.py
│   │   ├── redis_client.py
│   │   └── scheduler.py
│   ├── api/                      # роутеры
│   │   ├── routes/
│   │   │   ├── pages.py
│   │   │   ├── websocket.py
│   │   │   └── coins.py
│   │   └── dependencies.py
│   ├── services/                  # бизнес-логика
│   │   ├── price_generator.py
│   │   └── pubsub_manager.py
│   └── static/                    # статические файлы (CSS, JS)
├── templates/                      # HTML шаблоны
│   └── index.html
├── tests/                          # тесты
│   ├── test_price_generator.py
│   └── test_websocket.py
├── requirements.txt
├── docker-compose.yml
└── README.md

🔮 Планы по улучшению

    Подключение реального API (CoinGecko / Binance) вместо моковых данных.

    Добавление аутентификации и избранных монет.

    Поддержка нескольких графиков одновременно.

    Уведомления о резких изменениях цен (Web Push).

    PWA для установки на телефон.

⭐ Если проект оказался полезным, поставьте звезду на GitHub!
text

