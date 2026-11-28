# Менеджер задач

Приложение на **FastAPI + PostgreSQL + Celery + Redis + Docker**. Пользователь регистрируется, входит и ведёт свой список задач.

## Быстрый старт

```bash
docker compose up --build
```

- Сайт: http://localhost:8000
- Swagger: http://localhost:8000/docs

Пользователь с email `admin@example.com` получает роль admin.

## Разработка

```bash
pip install -r requirements.txt
pytest
alembic upgrade head
```

## Структура

```
app/auth/     регистрация, вход, JWT, роли
app/users/    пользователи
app/todos/    задачи
app/static/   фронтенд (HTML и CSS)
alembic/      миграции базы данных
tests/        тесты
```

## API

| Метод | Адрес | Описание |
|---|---|---|
| POST | `/auth/register` | регистрация |
| POST | `/auth/login` | вход, выдаёт JWT (5 раз в минуту) |
| GET | `/users/me` | мой профиль |
| GET | `/users` | все пользователи (только admin) |
| GET/POST | `/todos` | список / создание задачи (Celery шлёт уведомление) |
| PUT/DELETE | `/todos/{id}` | изменить / удалить задачу |
