# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml ./

RUN pip install --no-cache-dir --timeout=300 \
    fastapi==0.104.1 \
    uvicorn[standard]==0.24.0 \
    sqlalchemy==2.0.23 \
    asyncpg==0.29.0 \
    psycopg2-binary==2.9.9 \
    alembic==1.12.1 \
    redis==5.0.1 \
    celery==5.3.4 \
    aiohttp==3.9.1 \
    python-dotenv==1.0.0 \
    pydantic==2.5.0

COPY src/ ./src/

ENV DOCKER_ENV=true
ENV PYTHONPATH=/app

CMD ["python", "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]