import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"

import pytest
from fastapi.testclient import TestClient

from app.celery_app import celery_app
from app.database import Base, engine
from app.limiter import limiter
from app.main import app

celery_app.conf.task_always_eager = True
limiter.enabled = False

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def register_and_login(email, password="12345678"):
    client.post("/auth/register", json={"email": email, "password": password})
    response = client.post(
        "/auth/login", data={"username": email, "password": password}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_register_and_login():
    headers = register_and_login("user@example.com")
    response = client.get("/users/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == "user@example.com"


def test_wrong_password():
    client.post(
        "/auth/register", json={"email": "a@example.com", "password": "12345678"}
    )
    response = client.post(
        "/auth/login", data={"username": "a@example.com", "password": "wrong"}
    )
    assert response.status_code == 401


def test_create_and_list_todos():
    headers = register_and_login("user@example.com")
    response = client.post("/todos", json={"title": "Купить хлеб"}, headers=headers)
    assert response.status_code == 201
    response = client.get("/todos", headers=headers)
    assert len(response.json()) == 1


def test_todos_need_token():
    response = client.get("/todos")
    assert response.status_code == 401


def test_users_list_forbidden_for_user():
    headers = register_and_login("user@example.com")
    response = client.get("/users", headers=headers)
    assert response.status_code == 403


def test_users_list_allowed_for_admin():
    headers = register_and_login("admin@example.com")
    response = client.get("/users", headers=headers)
    assert response.status_code == 200
