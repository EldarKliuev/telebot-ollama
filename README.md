# TeleChat

Простой Telegram-бот для общения с LLM через Ollama.

## Требования

- Python 3.13+ (для локального запуска) или Docker
- Ollama с моделью qwen3
- Telegram Bot Token (от [@BotFather](https://t.me/botfather))

## Настройка

```bash
cp .env.example .env
```

Отредактируйте `.env` — укажите `BOT_TOKEN`.

## Запуск через Docker

```bash
docker-compose up -d
docker-compose exec ollama ollama pull qwen3
docker-compose logs -f bot
```

## Локальный запуск

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m bot
```

## Команды бота

- `/start` — Приветствие
- `/help` — Справка

## Структура проекта

```
bot/
├── __main__.py          # Точка входа
├── core/
│   └── config.py        # Конфигурация (pydantic-settings)
├── handlers/
│   ├── start.py         # /start, /help
│   └── chat.py          # Обработка сообщений
└── services/
    └── ollama_service.py # Ollama API
```
