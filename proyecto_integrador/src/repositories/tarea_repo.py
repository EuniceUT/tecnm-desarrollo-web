"""Repositorio de tareas sobre SQLAlchemy (Hito 3)."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models.orm import TareaORM
from ..schemas.comunes import EstadoTarea
from ..schemas.tarea import TareaCrear, TareaOut


class TareaRepositorio:
    def __init__(self, db: Session) -> None:
        self.db = db

    def crear(self, tablero_id: int, datos: TareaCrear) -> TareaOut:
        fila = TareaORM(
            tablero_id=tablero_id,
            titulo=datos.titulo,
            estado=datos.estado.value,
            prioridad=datos.prioridad.value,
            fecha_limite=datos.fecha_limite,
        )
        self.db.add(fila)
        self.db.flush()
        return TareaOut.model_validate(fila)

    def listar_por_tablero(
        self, tablero_id: int, estado: EstadoTarea | None = None
    ) -> list[TareaOut]:
        consulta = select(TareaORM).where(TareaORM.tablero_id == tablero_id)
        if estado is not None:
            consulta = consulta.where(TareaORM.estado == estado.value)
        filas = self.db.execute(consulta).scalars().all()
        return [TareaOut.model_validate(f) for f in filas]

    def obtener_por_id(self, tarea_id: int) -> TareaOut | None:
        fila = self.db.execute(
            select(TareaORM).where(TareaORM.id == tarea_id)
        ).scalar_one_or_none()
        return TareaOut.model_validate(fila) if fila else None

    def eliminar(self, tarea_id: int) -> None:
        fila = self.db.execute(
            select(TareaORM).where(TareaORM.id == tarea_id)
        ).scalar_one_or_none()
        if fila is not None:
            self.db.delete(fila)
