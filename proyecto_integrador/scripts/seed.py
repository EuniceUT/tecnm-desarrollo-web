"""Datos de ejemplo (ficticios) para desarrollo y demo.

Uso (desde la raíz del proyecto):

    alembic upgrade head     # crea el esquema
    python scripts/seed.py   # admin + 5 tableros de ejemplo

Crea:
  - usuario `admin` (rol admin, contraseña `admin123` — solo desarrollo)
  - usuario `demo`  (rol user,  contraseña `demo1234`)
  - 5 tableros de ejemplo con tareas variadas

No usa datos personales reales.
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import inspect, select  # noqa: E402

from src.core.security import hash_password  # noqa: E402
from src.db.session import SessionLocal, engine  # noqa: E402
from src.models.orm import TableroORM, TareaORM, UsuarioORM  # noqa: E402

TABLEROS_EJEMPLO = [
    ("Proyecto integrador", "Organización del curso DAB-2201", [
        ("Entregar la propuesta", "hecha", "alta", "2026-12-04"),
        ("Preparar checkpoint 2", "en_progreso", "media", "2026-12-18"),
    ]),
    ("Vida personal", "Pendientes de la casa", [
        ("Comprar material", "pendiente", "media", None),
        ("Pagar la colegiatura", "pendiente", "alta", "2026-12-10"),
    ]),
    ("Curso de inglés", "Práctica semanal", [
        ("Repasar vocabulario", "pendiente", "baja", None),
        ("Ver un episodio sin subtítulos", "en_progreso", "baja", None),
    ]),
    ("Ejercicio", "Rutina de la semana", [
        ("Correr 3 km", "hecha", "media", "2026-12-01"),
        ("Flexiones 3x15", "pendiente", "baja", None),
    ]),
    ("Lecturas", "Libros del semestre", [
        ("Leer capítulos 1-3", "en_progreso", "media", "2026-12-20"),
        ("Resumen del capítulo 4", "pendiente", "alta", "2026-12-22"),
    ]),
]


def main() -> None:
    if not inspect(engine).has_table("usuarios"):
        sys.exit("El esquema no existe. Ejecuta primero: alembic upgrade head")

    db = SessionLocal()
    try:
        admin = db.execute(
            select(UsuarioORM).where(UsuarioORM.usuario == "admin")
        ).scalar_one_or_none()
        if admin is None:
            db.add(
                UsuarioORM(
                    usuario="admin", password_hash=hash_password("admin123"), rol="admin"
                )
            )
        demo = db.execute(
            select(UsuarioORM).where(UsuarioORM.usuario == "demo")
        ).scalar_one_or_none()
        if demo is None:
            demo = UsuarioORM(
                usuario="demo", password_hash=hash_password("demo1234"), rol="user"
            )
            db.add(demo)
        db.flush()

        existentes = db.execute(
            select(TableroORM).where(TableroORM.usuario_id == demo.id)
        ).scalars().all()
        if existentes:
            print("Los datos de ejemplo ya existen; nada que hacer.")
            return

        for nombre, descripcion, tareas in TABLEROS_EJEMPLO:
            tablero = TableroORM(
                nombre=nombre, descripcion=descripcion, usuario_id=demo.id
            )
            db.add(tablero)
            db.flush()
            for titulo, estado, prioridad, fecha in tareas:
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
        print("Seed creado: admin/admin123, demo/demo1234 y 5 tableros de ejemplo.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
