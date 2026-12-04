"""Dependencias FastAPI; facilitan sustituir la persistencia en pruebas."""

from collections.abc import Generator

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from src.core.database import get_session
from src.core.security import JWTError, decode_access_token
from src.models import Usuario
from src.repositories.sqlalchemy_repository import SQLAlchemyRepository
from src.services.project import ProjectService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/token", auto_error=False)


def get_repositorio(session: Session = Depends(get_session)) -> SQLAlchemyRepository:
    return SQLAlchemyRepository(session)


def get_service(repository: SQLAlchemyRepository = Depends(get_repositorio)) -> ProjectService:
    return ProjectService(repository)


def get_current_user(
    token: str | None = Depends(oauth2_scheme),
    repository: SQLAlchemyRepository = Depends(get_repositorio),
) -> Usuario:
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Autenticación requerida o token inválido",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if token is None:
        raise unauthorized
    try:
        claims = decode_access_token(token)
        user_id = int(claims.get("sub", ""))
    except (JWTError, TypeError, ValueError):
        raise unauthorized
    user = repository.usuario_por_id(user_id)
    if user is None or claims.get("rol") != user.rol:
        raise unauthorized
    return user
