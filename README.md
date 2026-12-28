# telebot-ollama

Telegram bot that answers messages with a self-hosted LLM through [Ollama](https://ollama.com). Prompts go to your own Ollama server, not to a third-party AI API.

## Features

- Works with any chat model available in Ollama (`qwen3` by default)
- Configurable system prompt
- Hides the reasoning (`<think>`) output of thinking models
- Runs in Docker and deploys to a server over SSH with GitHub Actions

Each message is answered on its own: the bot does not keep conversation history.

## Quick start

You need Docker, a running Ollama server and a bot token from [@BotFather](https://t.me/BotFather).

```bash
ollama pull qwen3
cp .env.example .env   # set BOT_TOKEN
docker compose up -d --build
```

To run it without Docker, use Python 3.13 and set `OLLAMA_BASE_URL=http://localhost:11434` in `.env`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m bot
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `BOT_TOKEN` | required | Telegram bot token |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama address. `.env.example` uses `host.docker.internal` to reach Ollama on the Docker host |
| `OLLAMA_MODEL` | `qwen3` | Model name |
| `OLLAMA_SYSTEM_PROMPT` | `You are a helpful assistant.` | System prompt |

The bot has no user allowlist: anyone who finds it can use your model.

## Stack

Python 3.13, aiogram 3, httpx, pydantic-settings, Docker.

Server deployment is described, in Russian, in [docs/DEPLOY.md](docs/DEPLOY.md).
