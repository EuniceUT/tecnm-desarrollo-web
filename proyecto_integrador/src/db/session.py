"""Sesión de base de datos (SQLAlchemy 2.x).

- El esquema lo crea la migración de Alembic (`alembic upgrade head`).
- `get_db` es la dependencia de FastAPI: entrega una sesión por petición
  y la cierra siempre al terminar (commit explícito en los servicios).
"""
from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from ..core.config import obtener_config


class Base(DeclarativeBase):
    """Base declarativa de la que heredan todos los modelos ORM."""


def _crear_engine():
    cfg = obtener_config()
    url = cfg.DATABASE_URL
    opciones: dict = {}
    if url.startswith("sqlite"):
        # Necesario para que el TestClient (otro hilo) pueda usar la BD.
        opciones["connect_args"] = {"check_same_thread": False}
    return create_engine(url, **opciones)


engine = _crear_engine()
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def get_db() -> Iterator[Session]:
    """Dependencia: una sesión por petición, cerrada siempre al final."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
