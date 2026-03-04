```markdown
# 🚀 CryptoVision — мониторинг криптовалют в реальном времени

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![Redis](https://img.shields.io/badge/Redis-7.2-red?logo=redis)](https://redis.io)
[![WebSocket](https://img.shields.io/badge/WebSocket-实时-4A90E2?logo=socket.io)](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)
[![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?logo=chart.js)](https://www.chartjs.org)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-3.4-06B6D4?logo=tailwindcss)](https://tailwindcss.com)
[![Alpine.js](https://img.shields.io/badge/Alpine.js-3.14-8BC0D0?logo=alpinedotjs)](https://alpinejs.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**CryptoVision** — это веб-приложение для отслеживания цен криптовалют в реальном времени с использованием **WebSocket**, **Redis** (Pub/Sub + Streams) и **FastAPI**. Данные обновляются каждые 10 секунд (или с заданным интервалом) и мгновенно отображаются на графике. Поддерживается **светлая/тёмная тема**, кэширование истории и адаптивный дизайн.

![Демонстрация](https://via.placeholder.com/800x400?text=Интерфейс+CryptoVision)

## ✨ Возможности

- 📈 **Живой график** цен на Chart.js — обновляется автоматически.
- 🔄 **WebSocket + Redis Pub/Sub** — масштабируемая рассылка обновлений.
- 💾 **Redis Streams** — хранение последних 100 значений для истории.
- 🌗 **Светлая / тёмная тема** — переключается одной кнопкой.
- 🪙 **Поддержка 10+ криптовалют** — BTC, ETH, SOL, ADA, DOGE, XRP, DOT, MATIC, LTC, BCH.
- 📱 **Адаптивный дизайн** — Tailwind CSS + Alpine.js.
- ⚡ **Кэширование истории** на клиенте (localStorage) — мгновенная загрузка при повторных визитах.
- 🧪 **Тесты** — pytest для ключевых модулей.

## 🛠 Технологический стек

| Компонент       | Технология                                                                 |
|----------------|----------------------------------------------------------------------------|
| Бэкенд         | [FastAPI](https://fastapi.tiangolo.com), [Uvicorn](https://www.uvicorn.org) |
| База данных    | [Redis](https://redis.io) (асинхронный клиент `redis-py`)                 |
| Планировщик    | [APScheduler](https://apscheduler.readthedocs.io)                         |
| Веб-сокеты     | встроенные в FastAPI + Redis Pub/Sub                                      |
| Фронтенд       | [Tailwind CSS](https://tailwindcss.com), [Alpine.js](https://alpinejs.dev) |
| Графики        | [Chart.js](https://www.chartjs.org)                                       |
| Тестирование   | [pytest](https://pytest.org), `pytest-asyncio`                            |

## 🚀 Быстрый старт

### Предварительные требования
- Docker (для Redis) или локальный Redis
- Python 3.13+
- pip / poetry

### 1️⃣ Клонирование репозитория
```bash
git clone https://github.com/yourusername/crypto-monitor.git
cd crypto-monitor
```

### 2️⃣ Запуск Redis
```bash
docker run -d --name redis-crypto -p 6379:6379 redis:alpine
```
или через `docker-compose`:
```bash
docker-compose up -d
```

### 3️⃣ Установка зависимостей
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
# .venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

### 4️⃣ Запуск сервера
```bash
uvicorn app.main:app --reload
```
Сервер будет доступен по адресу: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## 📚 Использование

1. Откройте [http://127.0.0.1:8000](http://127.0.0.1:8000) в браузере.
2. Выберите интересующую монету в выпадающем списке.
3. Наблюдайте за динамикой цен на графике.
4. Переключайте тему (светлая/тёмная) кнопкой в правом верхнем углу.
5. Карточки с ценами показывают текущие значения для первых пяти монет (остальные доступны в селекторе).

## 📡 API Endpoints

### `GET /`
Главная страница (HTML).

### `GET /api/coins`
Возвращает список всех доступных монет с текущими ценами, названиями и цветами.

**Пример ответа:**
```json
[
  {"symbol": "btc", "name": "Bitcoin", "price": 45000.12, "color": "#F7931A"},
  ...
]
```

### `WebSocket /ws/{coin}`
Подключение к WebSocket для получения обновлений по выбранной монете. Первое сообщение содержит историю (`type: "history"`), последующие — реальные обновления.

## 🧪 Тестирование

```bash
pytest tests/ -v
```

## 🗂 Структура проекта

```
crypto-monitor/
├── app/
│   ├── main.py                 # точка входа
│   ├── core/                   # конфигурация, Redis, планировщик
│   ├── api/                     # роутеры (pages, websocket, coins)
│   ├── services/                # бизнес-логика (генерация цен, Pub/Sub)
│   └── static/                  # статические файлы (CSS, JS)
├── templates/                    # HTML шаблоны
├── tests/                        # тесты
├── requirements.txt
├── docker-compose.yml
└── README.md
```

## 🔮 Планы по улучшению

- [ ] Подключение реального API (CoinGecko / Binance) вместо моковых данных.
- [ ] Добавление аутентификации и избранных монет.
- [ ] Поддержка нескольких графиков одновременно.
- [ ] Уведомления о резких изменениях цен (Web Push).
- [ ] PWA для установки на телефон.

## 🤝 Вклад в проект

Буду рад любым улучшениям! Пожалуйста, создавайте issue или pull request.

## 📄 Лицензия

Распространяется под лицензией **MIT**. Подробнее в файле [LICENSE](LICENSE).

---

⭐ Если проект оказался полезным, поставьте звезду на GitHub!
```
