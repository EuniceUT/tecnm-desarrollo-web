# Pantera · Tablero → Tarea — imagen de producción (Hito 4)
# Build:  docker build -t proyecto .
# Run:    docker run --rm -p 8000:8000 --env-file .env proyecto

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# 1) Dependencias primero: si solo cambia el código, esta capa se reutiliza.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2) Código de la aplicación (sin .env, sin .venv, sin base de datos local:
#    eso lo aporta .dockerignore).
COPY alembic.ini ./
COPY migrations ./migrations
COPY scripts ./scripts
COPY src ./src
COPY frontend ./frontend

# 3) Usuario sin privilegios: el contenedor nunca corre como root.
RUN useradd --create-home --uid 10001 appuser \
    && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

# Crea el esquema con Alembic en cada arranque y levanta uvicorn escuchando
# en todas las interfaces. PORT puede sobreescribirse con --env-file/-e.
CMD ["sh", "-c", "alembic upgrade head && exec uvicorn src.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
