"""Datos de ejemplo (ficticios) para desarrollo y demo.

Uso (desde la raíz del proyecto):

    alembic upgrade head
    python -m scripts.seed

Requiere definir en `.env` (o como variable de entorno):

    SEED_ADMIN_USERNAME=admin
    SEED_ADMIN_PASSWORD=<clave larga y única>

Crea:
  - un usuario administrador con la clave indicada
  - 5 tableros de ejemplo, cada uno con una tarea

No usa datos personales reales ni credenciales predeterminadas.
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import inspect, select  # noqa: E402

from src.core.config import obtener_config  # noqa: E402
from src.core.security import hash_password  # noqa: E402
from src.db.session import SessionLocal, engine  # noqa: E402
from src.models.orm import TableroORM, TareaORM, UsuarioORM  # noqa: E402

ADMIN_USUARIO = obtener_config().SEED_ADMIN_USERNAME

TABLEROS_EJEMPLO = [
    (
        "Proyecto integrador",
        "Organización del curso DAB-2201",
        "Entregar la propuesta",
        "hecha",
        "alta",
        "2026-12-04",
    ),
    (
        "Vida personal",
        "Pendientes de la casa",
        "Comprar material",
        "pendiente",
        "media",
        None,
    ),
    (
        "Curso de inglés",
        "Práctica semanal",
        "Repasar vocabulario",
        "pendiente",
        "baja",
        None,
    ),
    (
        "Ejercicio",
        "Rutina de la semana",
        "Correr 3 km",
        "hecha",
        "media",
        "2026-12-01",
    ),
    (
        "Lecturas",
        "Libros del semestre",
        "Leer capítulos 1-3",
        "en_progreso",
        "media",
        "2026-12-20",
    ),
]


def main() -> None:
    clave = obtener_config().SEED_ADMIN_PASSWORD.strip()
    if not clave:
        sys.exit(
            "Define SEED_ADMIN_PASSWORD en .env (o como variable de entorno) "
            "antes de ejecutar el seed. No hay credenciales predeterminadas."
        )

    if not inspect(engine).has_table("usuarios"):
        sys.exit("El esquema no existe. Ejecuta primero: alembic upgrade head")

    db = SessionLocal()
    try:
        admin = db.execute(
            select(UsuarioORM).where(UsuarioORM.usuario == ADMIN_USUARIO)
        ).scalar_one_or_none()
        if admin is None:
            admin = UsuarioORM(
                usuario=ADMIN_USUARIO,
                password_hash=hash_password(clave),
                rol="admin",
            )
            db.add(admin)
            db.flush()

        existentes = db.execute(
            select(TableroORM).where(TableroORM.usuario_id == admin.id)
        ).scalars().all()
        if existentes:
            print("Los datos de ejemplo ya existen; nada que hacer.")
            return

        for nombre, descripcion, titulo, estado, prioridad, fecha in TABLEROS_EJEMPLO:
            tablero = TableroORM(
                nombre=nombre, descripcion=descripcion, usuario_id=admin.id
            )
            db.add(tablero)
            db.flush()
            db.add(
                TareaORM(
                    tablero_id=tablero.id,
                    titulo=titulo,
                    estado=estado,
                    prioridad=prioridad,
                    fecha_limite=date.fromisoformat(fecha) if fecha else None,
                )
            )
        db.commit()
        print(f"Seed creado: usuario {ADMIN_USUARIO} y 5 tableros de ejemplo.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
