"""Reglas de negocio para autenticación, tableros y tareas."""

from sqlalchemy.exc import IntegrityError

from src.core.security import create_access_token, hash_password, verify_password
from src.models import Tablero, Tarea, Usuario
from src.repositories.sqlalchemy_repository import SQLAlchemyRepository
from src.schemas.auth import RegistroIn
from src.schemas.boards import TableroCreate
from src.schemas.tasks import TareaCreate


class DuplicateUserError(Exception):
    pass


class InvalidCredentialsError(Exception):
    pass


class MissingResourceError(Exception):
    pass


class ForbiddenActionError(Exception):
    pass


class ProjectService:
    def __init__(self, repository: SQLAlchemyRepository):
        self.repository = repository

    def register(self, data: RegistroIn) -> Usuario:
        if self.repository.usuario_por_nombre(data.usuario):
            raise DuplicateUserError
        try:
            return self.repository.crear_usuario(
                usuario=data.usuario, password_hash=hash_password(data.password)
            )
        except IntegrityError as exc:
            raise DuplicateUserError from exc

    def login(self, *, usuario: str, password: str) -> str:
        entity = self.repository.usuario_por_nombre(usuario.strip().lower())
        if entity is None or not verify_password(password, entity.password_hash):
            raise InvalidCredentialsError
        return create_access_token(user_id=entity.id, role=entity.rol)

    def create_board(self, *, data: TableroCreate, actor: Usuario) -> Tablero:
        return self.repository.crear_tablero(nombre=data.nombre, usuario_id=actor.id)

    def list_boards(self, *, actor: Usuario) -> list[Tablero]:
        return self.repository.listar_tableros(actor=actor)

    def search_boards(self, *, actor: Usuario, text: str) -> list[Tablero]:
        return self.repository.buscar_tableros(actor=actor, texto=text)

    def list_tasks(self, *, tablero_id: int, actor: Usuario) -> list[Tarea]:
        self._require_board_access(tablero_id=tablero_id, actor=actor)
        return self.repository.listar_tareas(tablero_id=tablero_id)

    def create_task(self, *, tablero_id: int, data: TareaCreate, actor: Usuario) -> Tarea:
        board = self._require_board_access(tablero_id=tablero_id, actor=actor)
        # La sesión de la solicitud confirma ambas escrituras juntas. Si falla el
        # incremento, get_session revierte también la tarea insertada.
        task = self.repository.crear_tarea(
            tablero_id=tablero_id,
            titulo=data.titulo,
            estado=data.estado,
            prioridad=data.prioridad,
        )
        self.repository.incrementar_contador_tareas(board)
        return task

    def get_task(self, *, tarea_id: int, actor: Usuario) -> Tarea:
        task = self.repository.tarea_por_id(tarea_id)
        if task is None:
            raise MissingResourceError
        self._authorize_owner(board=task.tablero, actor=actor)
        return task

    def delete_task(self, *, tarea_id: int, actor: Usuario) -> None:
        task = self.repository.tarea_por_id(tarea_id)
        if task is None:
            raise MissingResourceError
        self._authorize_owner(board=task.tablero, actor=actor)
        self.repository.eliminar_tarea(task)

    def _require_board_access(self, *, tablero_id: int, actor: Usuario) -> Tablero:
        board = self.repository.tablero_por_id(tablero_id)
        if board is None:
            raise MissingResourceError
        self._authorize_owner(board=board, actor=actor)
        return board

    @staticmethod
    def _authorize_owner(*, board: Tablero, actor: Usuario) -> None:
        if actor.rol != "admin" and board.usuario_id != actor.id:
            raise ForbiddenActionError
