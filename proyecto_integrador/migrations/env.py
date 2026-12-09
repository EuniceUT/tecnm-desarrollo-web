"""Entorno de Alembic.

La URL y el esquema salen del proyecto real (`src/db/session.py`), así que
la migración siempre refleja los modelos ORM del código.
"""
import sys
from logging.config import fileConfig
from pathlib import Path

from alembic import context
from sqlalchemy import engine_from_config, pool

# Permite importar `src.*` ejecutando alembic desde la raíz del proyecto.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.core.config import obtener_config  # noqa: E402
from src.db.session import Base  # noqa: E402
from src.models import orm  # noqa: E402, F401  (registra los modelos)

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# La URL viene del entorno (.env / configuración del proyecto).
config.set_main_option("sqlalchemy.url", obtener_config().DATABASE_URL)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Ejecuta la migración en modo 'offline' (genera SQL sin conectar)."""
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Ejecuta la migración contra la base de datos."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
