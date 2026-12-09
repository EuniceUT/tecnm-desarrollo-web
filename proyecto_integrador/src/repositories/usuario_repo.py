"""Repositorio de usuarios sobre SQLAlchemy (Hito 3)."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models.orm import UsuarioORM


class UsuarioInterno:
    """Registro interno del usuario; incluye el hash, que nunca sale de esta capa."""

    def __init__(self, id: int, usuario: str, password_hash: str, rol: str) -> None:
        self.id = id
        self.usuario = usuario
        self.password_hash = password_hash
        self.rol = rol


class UsuarioRepositorio:
    """Acceso a datos de usuarios. Todas las consultas son parametrizadas."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def crear(self, usuario: str, password_hash: str, rol: str = "user") -> UsuarioInterno:
        fila = UsuarioORM(usuario=usuario, password_hash=password_hash, rol=rol)
        self.db.add(fila)
        self.db.flush()  # asigna el id sin hacer commit (la transacción la cierra el servicio)
        return UsuarioInterno(fila.id, fila.usuario, fila.password_hash, fila.rol)

    def obtener_por_id(self, usuario_id: int) -> UsuarioInterno | None:
        fila = self.db.execute(
            select(UsuarioORM).where(UsuarioORM.id == usuario_id)
        ).scalar_one_or_none()
        return (
            UsuarioInterno(fila.id, fila.usuario, fila.password_hash, fila.rol)
            if fila
            else None
        )

    def obtener_por_nombre(self, usuario: str) -> UsuarioInterno | None:
        fila = self.db.execute(
            select(UsuarioORM).where(UsuarioORM.usuario == usuario)
        ).scalar_one_or_none()
        return (
            UsuarioInterno(fila.id, fila.usuario, fila.password_hash, fila.rol)
            if fila
            else None
        )
