"""crear esquema usuarios, tableros y tareas

Revision ID: 0001
Revises:
Create Date: 2026-12-03
"""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "usuarios",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario", sa.String(length=30), nullable=False),
        sa.Column("password_hash", sa.String(length=100), nullable=False),
        sa.Column("rol", sa.String(length=10), nullable=False, server_default="user"),
        sa.UniqueConstraint("usuario", name="uq_usuarios_usuario"),
    )

    op.create_table(
        "tableros",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nombre", sa.String(length=80), nullable=False),
        sa.Column("descripcion", sa.String(length=500), nullable=True),
        sa.Column("usuario_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["usuario_id"], ["usuarios.id"], ondelete="CASCADE"
        ),
    )

    op.create_table(
        "tareas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("tablero_id", sa.Integer(), nullable=False),
        sa.Column("titulo", sa.String(length=120), nullable=False),
        sa.Column(
            "estado", sa.String(length=20), nullable=False, server_default="pendiente"
        ),
        sa.Column(
            "prioridad", sa.String(length=10), nullable=False, server_default="media"
        ),
        sa.Column("fecha_limite", sa.Date(), nullable=True),
        sa.ForeignKeyConstraint(
            ["tablero_id"], ["tableros.id"], ondelete="CASCADE"
        ),
    )


def downgrade() -> None:
    op.drop_table("tareas")
    op.drop_table("tableros")
    op.drop_table("usuarios")
