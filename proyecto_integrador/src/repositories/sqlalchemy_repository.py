"""Acceso a datos SQLAlchemy; no contiene lógica HTTP."""

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from src.models import Tablero, Tarea, Usuario


class SQLAlchemyRepository:
    def __init__(self, session: Session):
        self.session = session

    def usuario_por_nombre(self, usuario: str) -> Usuario | None:
        return self.session.scalar(select(Usuario).where(Usuario.usuario == usuario))

    def usuario_por_id(self, usuario_id: int) -> Usuario | None:
        return self.session.get(Usuario, usuario_id)

    def crear_usuario(self, *, usuario: str, password_hash: str, rol: str = "user") -> Usuario:
        entidad = Usuario(usuario=usuario, password_hash=password_hash, rol=rol)
        self.session.add(entidad)
        self.session.flush()
        return entidad

    def listar_tableros(self, *, actor: Usuario) -> list[Tablero]:
        consulta = select(Tablero).order_by(Tablero.id)
        if actor.rol != "admin":
            consulta = consulta.where(Tablero.usuario_id == actor.id)
        return list(self.session.scalars(consulta).all())

    def buscar_tableros(self, *, actor: Usuario, texto: str) -> list[Tablero]:
        # SQLAlchemy enlaza el patrón como parámetro; el contenido nunca se evalúa como SQL.
        consulta = select(Tablero).where(Tablero.nombre.ilike(f"%{texto}%")).order_by(Tablero.id)
        if actor.rol != "admin":
            consulta = consulta.where(Tablero.usuario_id == actor.id)
        return list(self.session.scalars(consulta).all())

    def tablero_por_id(self, tablero_id: int) -> Tablero | None:
        return self.session.get(Tablero, tablero_id)

    def crear_tablero(self, *, nombre: str, usuario_id: int) -> Tablero:
        entidad = Tablero(nombre=nombre, usuario_id=usuario_id, total_tareas=0)
        self.session.add(entidad)
        self.session.flush()
        return entidad

    def listar_tareas(self, *, tablero_id: int) -> list[Tarea]:
        consulta = select(Tarea).where(Tarea.tablero_id == tablero_id).order_by(Tarea.id)
        return list(self.session.scalars(consulta).all())

    def tarea_por_id(self, tarea_id: int) -> Tarea | None:
        consulta = select(Tarea).options(joinedload(Tarea.tablero)).where(Tarea.id == tarea_id)
        return self.session.scalar(consulta)

    def crear_tarea(self, *, tablero_id: int, titulo: str, estado: str, prioridad: str) -> Tarea:
        entidad = Tarea(
            tablero_id=tablero_id, titulo=titulo, estado=estado, prioridad=prioridad
        )
        self.session.add(entidad)
        self.session.flush()
        return entidad

    def incrementar_contador_tareas(self, tablero: Tablero) -> None:
        tablero.total_tareas += 1
        self.session.flush()

    def eliminar_tarea(self, tarea: Tarea) -> None:
        tablero = self.tablero_por_id(tarea.tablero_id)
        self.session.delete(tarea)
        if tablero is not None:
            tablero.total_tareas = max(0, tablero.total_tareas - 1)
        self.session.flush()
