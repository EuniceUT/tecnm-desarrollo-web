"""Reglas de negocio de tareas: pertenencia al tablero y permisos de borrado."""
from sqlalchemy.orm import Session

from ..core.errores import ErrorNegocio
from ..repositories.tablero_repo import TableroRepositorio
from ..repositories.tarea_repo import TareaRepositorio
from ..schemas.comunes import EstadoTarea
from ..schemas.tablero import TableroOut
from ..schemas.tarea import TareaCrear, TareaOut
from ..schemas.usuario import UsuarioOut


class TareaServicio:
    def __init__(
        self,
        tablero_repo: TableroRepositorio,
        tarea_repo: TareaRepositorio,
        db: Session,
    ) -> None:
        self.tablero_repo = tablero_repo
        self.tarea_repo = tarea_repo
        self.db = db

    def _tablero_del_usuario(
        self, tablero_id: int, usuario: UsuarioOut
    ) -> TableroOut:
        tablero = self.tablero_repo.obtener_por_id(tablero_id)
        if tablero is None or (
            tablero.usuario_id != usuario.id and usuario.rol != "admin"
        ):
            raise ErrorNegocio("Tablero no encontrado", 404)
        return tablero

    def listar_tareas(
        self,
        tablero_id: int,
        usuario: UsuarioOut,
        estado: EstadoTarea | None = None,
    ) -> list[TareaOut]:
        self._tablero_del_usuario(tablero_id, usuario)
        return self.tarea_repo.listar_por_tablero(tablero_id, estado)

    def crear(
        self, tablero_id: int, usuario: UsuarioOut, datos: TareaCrear
    ) -> TareaOut:
        self._tablero_del_usuario(tablero_id, usuario)
        try:
            tarea = self.tarea_repo.crear(tablero_id, datos)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        return tarea

    def obtener(self, tarea_id: int, usuario: UsuarioOut) -> TareaOut:
        tarea = self.tarea_repo.obtener_por_id(tarea_id)
        if tarea is None:
            raise ErrorNegocio("Tarea no encontrada", 404)
        self._tablero_del_usuario(tarea.tablero_id, usuario)
        return tarea

    def eliminar(self, tarea_id: int, usuario: UsuarioOut) -> None:
        tarea = self.tarea_repo.obtener_por_id(tarea_id)
        if tarea is None:
            raise ErrorNegocio("Tarea no encontrada", 404)
        tablero = self.tablero_repo.obtener_por_id(tarea.tablero_id)
        if tablero.usuario_id != usuario.id and usuario.rol != "admin":
            # La guía pide 403 explícito cuando la tarea existe pero no es tuya.
            raise ErrorNegocio("No tienes permiso para eliminar esta tarea", 403)
        try:
            self.tarea_repo.eliminar(tarea_id)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
