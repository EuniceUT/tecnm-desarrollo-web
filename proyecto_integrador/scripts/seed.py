"""Crea un administrador y cinco tableros con tareas ficticias de ejemplo."""

import os

from sqlalchemy import select

from src.core.database import SessionLocal
from src.core.security import hash_password
from src.models import Tablero, Tarea, Usuario

SAMPLE_BOARDS = [
    ("Plan académico", "Revisar lecturas", "pendiente", "media"),
    ("Proyecto web", "Definir contrato de API", "en_progreso", "alta"),
    ("Organización personal", "Ordenar pendientes", "pendiente", "baja"),
    ("Laboratorio", "Documentar validaciones", "pendiente", "media"),
    ("Entrega final", "Preparar demostración", "pendiente", "alta"),
]


def seed() -> None:
    username = os.getenv("SEED_ADMIN_USERNAME", "admin")
    password = os.getenv("SEED_ADMIN_PASSWORD")
    if not password:
        raise SystemExit("Define SEED_ADMIN_PASSWORD antes de ejecutar el seed")

    with SessionLocal.begin() as session:
        admin = session.scalar(select(Usuario).where(Usuario.usuario == username.lower()))
        if admin is None:
            admin = Usuario(
                usuario=username.lower(), password_hash=hash_password(password), rol="admin"
            )
            session.add(admin)
            session.flush()

        sample_exists = session.scalar(
            select(Tablero.id).where(Tablero.usuario_id == admin.id).limit(1)
        )
        if sample_exists is None:
            for board_name, task_title, state, priority in SAMPLE_BOARDS:
                board = Tablero(nombre=board_name, usuario_id=admin.id, total_tareas=1)
                session.add(board)
                session.flush()
                session.add(
                    Tarea(
                        tablero_id=board.id,
                        titulo=task_title,
                        estado=state,
                        prioridad=priority,
                    )
                )
    print(f"Seed listo: administrador '{username}' y 5 tableros ficticios.")


if __name__ == "__main__":
    seed()
