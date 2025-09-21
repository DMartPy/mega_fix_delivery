import os

from celery import Celery
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# RabbitMQ
RABBITMQ_URL = os.getenv("RABBITMQ_URL")

celery_app = Celery(
    "package_tasks",
    broker=RABBITMQ_URL,
    backend="rpc://",
    include=["src.utils.celery.tasks"]
)
