"""Repositorio de tableros sobre SQLAlchemy (Hito 3).

Todas las consultas usan `select(...).where(...)` de SQLAlchemy, que genera
SQL parametrizado: el texto del usuario nunca se concatena en la consulta.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models.orm import TableroORM
from ..schemas.tablero import TableroCrear, TableroOut


class TableroRepositorio:
    def __init__(self, db: Session) -> None:
        self.db = db

    def crear(self, usuario_id: int, datos: TableroCrear) -> TableroOut:
        fila = TableroORM(
            nombre=datos.nombre, descripcion=datos.descripcion, usuario_id=usuario_id
        )
        self.db.add(fila)
        self.db.flush()
        return TableroOut.model_validate(fila)

    def listar_todos(self) -> list[TableroOut]:
        filas = self.db.execute(select(TableroORM)).scalars().all()
        return [TableroOut.model_validate(f) for f in filas]

    def listar_por_usuario(self, usuario_id: int) -> list[TableroOut]:
        filas = self.db.execute(
            select(TableroORM).where(TableroORM.usuario_id == usuario_id)
        ).scalars().all()
        return [TableroOut.model_validate(f) for f in filas]

    def obtener_por_id(self, tablero_id: int) -> TableroOut | None:
        fila = self.db.execute(
            select(TableroORM).where(TableroORM.id == tablero_id)
        ).scalar_one_or_none()
        return TableroOut.model_validate(fila) if fila else None

    def buscar(self, texto: str, usuario_id: int | None = None) -> list[TableroOut]:
        """Búsqueda por nombre con LIKE parametrizado (inmune a SQL Injection).

        Si `usuario_id` no es None solo devuelve los tableros de ese usuario.
        """
        consulta = select(TableroORM).where(TableroORM.nombre.like(f"%{texto}%"))
        if usuario_id is not None:
            consulta = consulta.where(TableroORM.usuario_id == usuario_id)
        filas = self.db.execute(consulta).scalars().all()
        return [TableroOut.model_validate(f) for f in filas]
