# Деплой на собственный сервер

Сборка и деплой запускаются через **GitHub Actions** при каждом `push` в ветку `main` (или вручную из вкладки Actions).

## 1. Подготовка сервера

На сервере должны быть установлены:

- **Git**
- **Docker** и **Docker Compose**
- Доступ по **SSH** (ключ или пароль; в примере ниже — ключ)

Первый раз клонируйте репозиторий в каталог, откуда будет идти деплой (например `~/TeleChat`):

```bash
cd ~
git clone https://github.com/YOUR_USERNAME/TeleChat.git
cd TeleChat
```

Создайте на сервере файл **`.env`** (он не хранится в репозитории):

```bash
nano .env
```

Минимум переменных:

```
BOT_TOKEN=ваш_токен_бота
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3
```

Если Ollama/Postgres/Redis в другом месте — укажите нужные хосты и порты.

## 2. Секреты в GitHub

В репозитории: **Settings → Secrets and variables → Actions** создайте секреты:

| Секрет            | Описание                                      |
|-------------------|-----------------------------------------------|
| `DEPLOY_HOST`     | IP или домен сервера (например `123.45.67.89`) |
| `DEPLOY_USER`     | SSH-пользователь (например `deploy` или `root`) |
| `DEPLOY_SSH_KEY`  | Приватный SSH-ключ (содержимое `id_rsa`)      |
| `DEPLOY_PATH`     | *(необязательно)* Полный путь к папке с репо на сервере (например `/home/deploy/TeleChat`). Если не задан — используется `~/TeleChat`. |

### Как получить SSH-ключ для деплоя

На своей машине (или на сервере):

```bash
ssh-keygen -t ed25519 -C "github-deploy" -f deploy_key -N ""
```

- Публичный ключ (`deploy_key.pub`) добавьте на сервер в `~/.ssh/authorized_keys` пользователя, под которым заходите по SSH.
- Содержимое **приватного** ключа (`deploy_key`) целиком скопируйте в секрет `DEPLOY_SSH_KEY` в GitHub.

## 3. Как происходит деплой

При `push` в `main` (или при ручном запуске workflow):

1. GitHub Actions подключается к серверу по SSH.
2. Переходит в каталог репозитория (`DEPLOY_PATH` или `~/TeleChat`).
3. Выполняет `git fetch` и `git reset --hard origin/main`.
4. Запускает `docker compose up -d --build`.

Контейнеры пересобираются и перезапускаются с новым кодом.

## 4. Ручной запуск

Вкладка **Actions** → workflow **Deploy to server** → **Run workflow** → выбрать ветку и запустить.

## 5. Если на сервере несколько сервисов (Postgres, Redis, Ollama)

Текущий `docker-compose.yml` собирает только бота. Если Postgres/Redis/Ollama тоже должны быть в Docker на этом сервере — добавьте их в `docker-compose.yml` и при деплое они будут подниматься вместе с ботом. Если они уже установлены на хосте — оставьте в `.env` нужные адреса (например `OLLAMA_BASE_URL=http://host.docker.internal:11434`).
