from fastapi import APIRouter, Depends, Query

from ..core.deps import (
    get_tablero_servicio,
    get_tarea_servicio,
    get_usuario_actual,
)
from ..schemas.comunes import EstadoTarea
from ..schemas.tablero import TableroCrear, TableroOut
from ..schemas.tarea import TareaCrear, TareaOut
from ..schemas.usuario import UsuarioOut
from ..services import TableroServicio, TareaServicio

router = APIRouter(prefix="/api/tableros", tags=["Tableros"])


# Declarada antes que las rutas con {tablero_id} por claridad en OpenAPI.
@router.get(
    "/buscar",
    response_model=list[TableroOut],
    summary="Busca tableros por nombre",
)
def buscar_tableros(
    texto: str = Query(
        min_length=1,
        max_length=80,
        description="Texto que debe contener el nombre del tablero",
        examples=["integrador"],
    ),
    usuario: UsuarioOut = Depends(get_usuario_actual),
    servicio: TableroServicio = Depends(get_tablero_servicio),
) -> list[TableroOut]:
    """Búsqueda con consulta parametrizada (inmune a SQL Injection).

    Un usuario solo busca entre sus tableros; un `admin` busca en todos.
    Un payload como `' OR '1'='1` devuelve 200 con lista vacía.
    """
    return servicio.buscar(usuario, texto)


@router.get("", response_model=list[TableroOut], summary="Lista los tableros del usuario")
def listar_tableros(
    usuario: UsuarioOut = Depends(get_usuario_actual),
    servicio: TableroServicio = Depends(get_tablero_servicio),
) -> list[TableroOut]:
    """Devuelve los tableros del usuario; un `admin` ve todos."""
    return servicio.listar(usuario)


@router.post("", response_model=TableroOut, status_code=201, summary="Crea un tablero")
def crear_tablero(
    datos: TableroCrear,
    usuario: UsuarioOut = Depends(get_usuario_actual),
    servicio: TableroServicio = Depends(get_tablero_servicio),
) -> TableroOut:
    return servicio.crear(usuario, datos)


@router.get(
    "/{tablero_id}/tareas",
    response_model=list[TareaOut],
    summary="Lista las tareas de un tablero",
)
def listar_tareas(
    tablero_id: int,
    estado: EstadoTarea | None = Query(
        default=None, description="Filtro opcional: pendiente | en_progreso | hecha"
    ),
    usuario: UsuarioOut = Depends(get_usuario_actual),
    servicio: TareaServicio = Depends(get_tarea_servicio),
) -> list[TareaOut]:
    """Lista las tareas de un tablero visible, con filtro opcional por estado."""
    return servicio.listar_tareas(tablero_id, usuario, estado)


@router.post(
    "/{tablero_id}/tareas",
    response_model=TareaOut,
    status_code=201,
    summary="Crea una tarea dentro de un tablero",
)
def crear_tarea(
    tablero_id: int,
    datos: TareaCrear,
    usuario: UsuarioOut = Depends(get_usuario_actual),
    servicio: TareaServicio = Depends(get_tarea_servicio),
) -> TareaOut:
    return servicio.crear(tablero_id, usuario, datos)
