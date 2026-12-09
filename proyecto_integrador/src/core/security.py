"""Seguridad: hash de contraseñas con bcrypt y tokens JWT firmados."""
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from ..schemas.usuario import UsuarioOut
from .config import obtener_config


def hash_password(password: str) -> str:
    """Genera un hash bcrypt de la contraseña (nunca se guarda el texto plano)."""
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    """Compara una contraseña en texto plano contra su hash."""
    try:
        return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
    except ValueError:
        return False


def crear_token(usuario: UsuarioOut) -> str:
    """Firma un JWT con el id, el rol y la expiración configurada."""
    cfg = obtener_config()
    ahora = datetime.now(timezone.utc)
    payload = {
        "sub": str(usuario.id),
        "rol": usuario.rol,
        "iat": ahora,
        "exp": ahora + timedelta(minutes=cfg.EXPIRA_MINUTOS),
    }
    return jwt.encode(payload, cfg.SECRET_KEY, algorithm=cfg.ALGORITMO_JWT)


def decodificar_token(token: str) -> dict:
    """Valida la firma y la expiración; lanza jwt.InvalidTokenError si no es válido."""
    cfg = obtener_config()
    return jwt.decode(token, cfg.SECRET_KEY, algorithms=[cfg.ALGORITMO_JWT])
