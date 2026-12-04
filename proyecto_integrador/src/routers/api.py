"""Contrato HTTP de la API."""

from fastapi import APIRouter, Depends, Query, Response, status

from src.core.config import ACCESS_TOKEN_MINUTES
from src.core.dependencies import get_current_user, get_service
from src.models import Usuario
from src.schemas.auth import LoginIn, RegistroIn, TokenOut, UsuarioOut
from src.schemas.boards import TableroCreate, TableroList, TableroOut
from src.schemas.tasks import TareaCreate, TareaList, TareaOut
from src.services.project import ProjectService

router = APIRouter(prefix="/api")


@router.post(
    "/registro", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED,
    summary="Registrar una cuenta de usuario",
)
def register(data: RegistroIn, service: ProjectService = Depends(get_service)):
    return service.register(data)


@router.post("/token", response_model=TokenOut, summary="Obtener un JWT")
def login(data: LoginIn, service: ProjectService = Depends(get_service)):
    token = service.login(usuario=data.usuario, password=data.password)
    return TokenOut(access_token=token, expires_in=ACCESS_TOKEN_MINUTES * 60)


@router.get("/tableros/buscar", response_model=TableroList, summary="Buscar tableros propios")
def search_boards(
    texto: str = Query(min_length=1, max_length=100),
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return {"tableros": service.search_boards(actor=actor, text=texto)}


@router.get("/tableros", response_model=TableroList, summary="Listar tableros visibles")
def list_boards(
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return {"tableros": service.list_boards(actor=actor)}


@router.post(
    "/tableros", response_model=TableroOut, status_code=status.HTTP_201_CREATED,
    summary="Crear un tablero",
)
def create_board(
    data: TableroCreate,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return service.create_board(data=data, actor=actor)


@router.get(
    "/tableros/{tablero_id}/tareas", response_model=TareaList,
    summary="Listar tareas de un tablero",
)
def list_tasks(
    tablero_id: int,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return {"tareas": service.list_tasks(tablero_id=tablero_id, actor=actor)}


@router.post(
    "/tableros/{tablero_id}/tareas", response_model=TareaOut,
    status_code=status.HTTP_201_CREATED, summary="Crear una tarea",
)
def create_task(
    tablero_id: int,
    data: TareaCreate,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return service.create_task(tablero_id=tablero_id, data=data, actor=actor)


@router.get("/tareas/{tarea_id}", response_model=TareaOut, summary="Consultar una tarea")
def get_task(
    tarea_id: int,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return service.get_task(tarea_id=tarea_id, actor=actor)


@router.delete(
    "/tareas/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar una tarea propia o como administrador",
)
def delete_task(
    tarea_id: int,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    service.delete_task(tarea_id=tarea_id, actor=actor)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
