from fastapi import APIRouter, Depends

from ..core.deps import get_usuario_servicio
from ..schemas.usuario import LoginEntrada, TokenOut, UsuarioCrear, UsuarioOut
from ..services import UsuarioServicio

router = APIRouter(tags=["Autenticación"])


@router.post(
    "/api/registro",
    response_model=UsuarioOut,
    status_code=201,
    summary="Crea un usuario",
)
def registro(
    datos: UsuarioCrear,
    servicio: UsuarioServicio = Depends(get_usuario_servicio),
) -> UsuarioOut:
    """Registra un usuario con contraseña hasheada (bcrypt) y rol `user`."""
    return servicio.registrar(datos)


@router.post(
    "/api/token",
    response_model=TokenOut,
    summary="Login y JWT",
)
def token(
    datos: LoginEntrada,
    servicio: UsuarioServicio = Depends(get_usuario_servicio),
) -> TokenOut:
    """Devuelve un token JWT firmado si las credenciales son correctas (401 si no)."""
    return servicio.autenticar(datos)
