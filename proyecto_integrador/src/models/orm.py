"""Modelos ORM (SQLAlchemy 2.x) del dominio Tablero → Tarea → Usuario.

Esquema (lo crea la migración `migrations/versions/0001_crear_esquema.py`):

    usuarios  (id PK, usuario UNIQUE, password_hash, rol)
    tableros  (id PK, nombre, descripcion, usuario_id FK -> usuarios.id)
    tareas     (id PK, tablero_id FK -> tableros.id, titulo, estado,
                prioridad, fecha_limite)

Todas las consultas se hacen con consultas parametrizadas de SQLAlchemy
(`select(...).where(...)`); nunca se concatena SQL con datos del usuario.
"""
from datetime import date

from sqlalchemy import Date, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..db.session import Base


class UsuarioORM(Base):
    __tablename__ = "usuarios"
    __table_args__ = (UniqueConstraint("usuario", name="uq_usuarios_usuario"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario: Mapped[str] = mapped_column(String(30), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(100), nullable=False)
    rol: Mapped[str] = mapped_column(String(10), nullable=False, default="user")

    tableros: Mapped[list["TableroORM"]] = relationship(
        back_populates="dueno", cascade="all, delete-orphan"
    )


class TableroORM(Base):
    __tablename__ = "tableros"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(String(500))
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False
    )

    dueno: Mapped[UsuarioORM] = relationship(back_populates="tableros")
    tareas: Mapped[list["TareaORM"]] = relationship(
        back_populates="tablero", cascade="all, delete-orphan"
    )


class TareaORM(Base):
    __tablename__ = "tareas"

    id: Mapped[int] = mapped_column(primary_key=True)
    tablero_id: Mapped[int] = mapped_column(
        ForeignKey("tableros.id", ondelete="CASCADE"), nullable=False
    )
    titulo: Mapped[str] = mapped_column(String(120), nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="pendiente")
    prioridad: Mapped[str] = mapped_column(String(10), nullable=False, default="media")
    fecha_limite: Mapped[date | None] = mapped_column(Date)

    tablero: Mapped[TableroORM] = relationship(back_populates="tareas")
