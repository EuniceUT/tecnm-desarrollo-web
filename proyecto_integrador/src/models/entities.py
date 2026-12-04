"""Entidades ORM del dominio Tablero → Tarea."""

from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Usuario(Base):
    __tablename__ = "usuarios"
    __table_args__ = (
        CheckConstraint("rol IN ('user', 'admin')", name="ck_usuarios_rol"),
        UniqueConstraint("usuario", name="uq_usuarios_usuario"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario: Mapped[str] = mapped_column(String(30), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    rol: Mapped[str] = mapped_column(String(10), nullable=False, default="user")
    creado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
    tableros: Mapped[list["Tablero"]] = relationship(
        back_populates="propietario", cascade="all, delete-orphan"
    )


class Tablero(Base):
    __tablename__ = "tableros"
    __table_args__ = (
        CheckConstraint("total_tareas >= 0", name="ck_tableros_total_tareas"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False, index=True
    )
    total_tareas: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    creado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
    propietario: Mapped[Usuario] = relationship(back_populates="tableros")
    tareas: Mapped[list["Tarea"]] = relationship(
        back_populates="tablero", cascade="all, delete-orphan", passive_deletes=True
    )


class Tarea(Base):
    __tablename__ = "tareas"
    __table_args__ = (
        CheckConstraint(
            "estado IN ('pendiente', 'en_progreso', 'hecha')", name="ck_tareas_estado"
        ),
        CheckConstraint("prioridad IN ('baja', 'media', 'alta')", name="ck_tareas_prioridad"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    tablero_id: Mapped[int] = mapped_column(
        ForeignKey("tableros.id", ondelete="CASCADE"), nullable=False, index=True
    )
    titulo: Mapped[str] = mapped_column(String(120), nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="pendiente")
    prioridad: Mapped[str] = mapped_column(String(10), nullable=False, default="media")
    creado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
    tablero: Mapped[Tablero] = relationship(back_populates="tareas")
