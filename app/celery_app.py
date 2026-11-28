from celery import Celery

from app.config import REDIS_URL

celery_app = Celery(
    "app",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=["app.tasks"],
)
