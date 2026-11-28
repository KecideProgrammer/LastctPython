# Todo App (FastAPI)

## Запуск
docker compose up --build

Сайт: http://localhost:8000
Документация API: http://localhost:8000/docs

Пользователь с email admin@example.com получает роль admin.

## Тесты
pip install -r requirements.txt
pytest

## Миграции
alembic upgrade head
