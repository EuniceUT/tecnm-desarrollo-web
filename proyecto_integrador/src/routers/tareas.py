from fastapi import APIRouter, Depends

from ..core.deps import get_tarea_servicio, get_usuario_actual
from ..schemas.tarea import TareaOut
from ..schemas.usuario import UsuarioOut
from ..services import TareaServicio

router = APIRouter(prefix="/api/tareas", tags=["Tareas"])


@router.get("/{tarea_id}", response_model=TareaOut, summary="Consulta una tarea")
def obtener_tarea(
    tarea_id: int,
    usuario: UsuarioOut = Depends(get_usuario_actual),
    servicio: TareaServicio = Depends(get_tarea_servicio),
) -> TareaOut:
    """Devuelve la tarea si el usuario es dueño del tablero o admin (404 si no)."""
    return servicio.obtener(tarea_id, usuario)


@router.delete("/{tarea_id}", status_code=204, summary="Elimina una tarea")
def eliminar_tarea(
    tarea_id: int,
    usuario: UsuarioOut = Depends(get_usuario_actual),
    servicio: TareaServicio = Depends(get_tarea_servicio),
) -> None:
    """Elimina la tarea: 204 si eres dueño o admin, 403 si es de otro usuario."""
    servicio.eliminar(tarea_id, usuario)
