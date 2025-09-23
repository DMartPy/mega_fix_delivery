from celery import Celery

from src.config.settings import REAL_RABBITMQ_URL

celery_app = Celery(
    "package_tasks",
    broker=REAL_RABBITMQ_URL,
    backend="rpc://",
    include=["src.utils.celery.tasks"]
)
