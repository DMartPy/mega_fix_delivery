"""
Настройки приложения
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
env_path = Path(__file__).parent.parent.parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
else:
    # Если .env файл не найден, загружаем из корня проекта
    load_dotenv()

def get_env(key: str, default: str = None) -> str:
    """Получить переменную окружения"""
    value = os.getenv(key, default)
    if value is None:
        raise ValueError(f"Environment variable {key} is required")
    return value

def get_bool_env(key: str, default: bool = False) -> bool:
    """Получить булеву переменную окружения"""
    value = os.getenv(key, str(default)).lower()
    return value in ("true", "1", "yes", "on")

def get_int_env(key: str, default: int = None) -> int:
    """Получить целочисленную переменную окружения"""
    value = os.getenv(key)
    if value is None:
        if default is None:
            raise ValueError(f"Environment variable {key} is required")
        return default
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"Environment variable {key} must be an integer")

# Application settings
APP_NAME = get_env("APP_NAME", "Delivery API")
APP_VERSION = get_env("APP_VERSION", "1.0.0")
DEBUG = get_bool_env("DEBUG", False)

# Database settings
DATABASE_URL = get_env("DATABASE_URL")
DATABASE_URL_DOCKER = get_env("DATABASE_URL_DOCKER")

# Redis settings
REDIS_URL = get_env("REDIS_URL")
REDIS_URL_DOCKER = get_env("REDIS_URL_DOCKER")

# RabbitMQ settings
RABBITMQ_URL = get_env("RABBITMQ_URL")
RABBITMQ_URL_DOCKER = get_env("RABBITMQ_URL_DOCKER")

# Session settings
SESSION_COOKIE_NAME = get_env("SESSION_COOKIE_NAME", "session_id")
SESSION_MAX_AGE = get_int_env("SESSION_MAX_AGE", 2592000)

# Logging settings
LOG_LEVEL = get_env("LOG_LEVEL", "INFO")
LOG_FORMAT = get_env("LOG_FORMAT", "%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# External API settings
CBR_API_URL = get_env("CBR_API_URL", "https://www.cbr-xml-daily.ru/daily_json.js")
CBR_API_TIMEOUT = get_int_env("CBR_API_TIMEOUT", 5)

# Cache settings
CACHE_KEY_PREFIX = get_env("CACHE_KEY_PREFIX", "delivery")
CACHE_TTL = get_int_env("CACHE_TTL", 3600)

# Docker settings
DOCKER_ENV = get_bool_env("DOCKER_ENV", False)
PYTHONPATH = get_env("PYTHONPATH", "/app")

# Определяем URL для базы данных в зависимости от окружения
if DOCKER_ENV:
    REAL_DATABASE_URL = DATABASE_URL_DOCKER
    REAL_REDIS_URL = REDIS_URL_DOCKER
    REAL_RABBITMQ_URL = RABBITMQ_URL_DOCKER
else:
    REAL_DATABASE_URL = DATABASE_URL
    REAL_REDIS_URL = REDIS_URL
    REAL_RABBITMQ_URL = RABBITMQ_URL
