# FastAPI Service

Простой учебный микросервис на FastAPI с двумя GET-эндпоинтами.

## Запуск в Docker

Установите и запустите Docker Desktop (или Docker Engine), откройте терминал в папке проекта и выполните:

```bash
docker build -t fastapi-service .
docker run -d --name fastapi-service -p 127.0.0.1:8000:8000 fastapi-service
```

## Эндпоинты

| Метод | URL | Ответ |
| --- | --- | --- |
| GET | http://localhost:8000/ | `{"message":"Hello, FastAPI!"}` |
| GET | http://localhost:8000/health | `{"status":"ok"}` |

Swagger UI: http://localhost:8000/docs

Проверить контейнер: `docker ps`.
В его статусе после успешной проверки здоровья появится `healthy`.

Остановка и удаление контейнера:

```bash
docker rm -f fastapi-service
```

## Запуск без Docker (необязательно)

Необходим Python 3.10 или новее.

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

## CI

GitHub Actions автоматически собирает Docker-образ при push и pull request, запускает контейнер, проверяет ответы двух эндпоинтов и удаляет контейнер после проверки.

## Файлы проекта

- `main.py` — приложение и два эндпоинта.
- `requirements.txt` — зависимости Python.
- `Dockerfile` — сборка и запуск контейнера, healthcheck.
- `.gitignore` — исключения для Git.
- `.dockerignore` — исключения при сборке Docker-образа.
- `.github/workflows/ci.yml` — непрерывная интеграция.
