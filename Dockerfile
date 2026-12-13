FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOST=0.0.0.0 \
    PORT=8080

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/
COPY tests/ ./tests/
COPY run.py .env.example README.md ./

# Pre-seed SQLite bank inside image so startup is instant
RUN python -c "import asyncio; from app.services.seed import seed_database; print(asyncio.run(seed_database()))"

EXPOSE 8080

CMD ["python", "run.py"]
