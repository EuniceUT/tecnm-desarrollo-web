"""Crea usuarios, tableros y tareas.

Revision ID: 0001_initial
Revises:
Create Date: 2026-12-03
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0001_initial"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "usuarios",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario", sa.String(length=30), nullable=False),
        sa.Column("password_hash", sa.String(length=255), nullable=False),
        sa.Column("rol", sa.String(length=10), nullable=False),
        sa.Column(
            "creado_en", sa.DateTime(timezone=True), server_default=sa.func.current_timestamp(),
            nullable=False,
        ),
        sa.CheckConstraint("rol IN ('user', 'admin')", name="ck_usuarios_rol"),
        sa.UniqueConstraint("usuario", name="uq_usuarios_usuario"),
    )
    op.create_table(
        "tableros",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nombre", sa.String(length=100), nullable=False),
        sa.Column("usuario_id", sa.Integer(), nullable=False),
        sa.Column("total_tareas", sa.Integer(), server_default="0", nullable=False),
        sa.Column(
            "creado_en", sa.DateTime(timezone=True), server_default=sa.func.current_timestamp(),
            nullable=False,
        ),
        sa.CheckConstraint("total_tareas >= 0", name="ck_tableros_total_tareas"),
        sa.ForeignKeyConstraint(["usuario_id"], ["usuarios.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_tableros_nombre", "tableros", ["nombre"])
    op.create_index("ix_tableros_usuario_id", "tableros", ["usuario_id"])

    op.create_table(
        "tareas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("tablero_id", sa.Integer(), nullable=False),
        sa.Column("titulo", sa.String(length=120), nullable=False),
        sa.Column("estado", sa.String(length=20), nullable=False),
        sa.Column("prioridad", sa.String(length=10), nullable=False),
        sa.Column(
            "creado_en", sa.DateTime(timezone=True), server_default=sa.func.current_timestamp(),
            nullable=False,
        ),
        sa.CheckConstraint(
            "estado IN ('pendiente', 'en_progreso', 'hecha')", name="ck_tareas_estado"
        ),
        sa.CheckConstraint("prioridad IN ('baja', 'media', 'alta')", name="ck_tareas_prioridad"),
        sa.ForeignKeyConstraint(["tablero_id"], ["tableros.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_tareas_tablero_id", "tareas", ["tablero_id"])


def downgrade() -> None:
    op.drop_index("ix_tareas_tablero_id", table_name="tareas")
    op.drop_table("tareas")
    op.drop_index("ix_tableros_usuario_id", table_name="tableros")
    op.drop_index("ix_tableros_nombre", table_name="tableros")
    op.drop_table("tableros")
    op.drop_table("usuarios")
