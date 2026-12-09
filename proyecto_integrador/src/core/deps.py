"""Dependencias de FastAPI: autenticación JWT e inyección de capas.

Cada petición recibe una sesión de base de datos (`get_db`) que se cierra
al terminar; los repositorios, servicios y el usuario actual comparten
esa sesión (una sola transacción por petición).
"""
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from ..core.security import decodificar_token
from ..db.session import get_db
from ..repositories import TableroRepositorio, TareaRepositorio, UsuarioRepositorio
from ..schemas.usuario import UsuarioOut
from ..services import TableroServicio, TareaServicio, UsuarioServicio

_bearer = HTTPBearer(auto_error=False)


# ------------------------------------------------------------------ servicios
def get_usuario_servicio(db: Session = Depends(get_db)) -> UsuarioServicio:
    return UsuarioServicio(
        UsuarioRepositorio(db), TableroRepositorio(db), db
    )


def get_tablero_servicio(db: Session = Depends(get_db)) -> TableroServicio:
    return TableroServicio(TableroRepositorio(db), db)


def get_tarea_servicio(db: Session = Depends(get_db)) -> TareaServicio:
    return TareaServicio(TableroRepositorio(db), TareaRepositorio(db), db)


# --------------------------------------------------------------- autenticación
def get_usuario_actual(
    credenciales: HTTPAuthorizationCredentials | None = Depends(_bearer),
    servicio: UsuarioServicio = Depends(get_usuario_servicio),
) -> UsuarioOut:
    """Valida el Bearer token y devuelve el usuario de la petición."""
    if credenciales is None:
        raise HTTPException(
            status_code=401,
            detail="Falta el token de acceso",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        datos = decodificar_token(credenciales.credentials)
        usuario_id = int(datos.get("sub", ""))
    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    usuario = servicio.obtener_por_id(usuario_id)
    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Token inválido",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return usuario
