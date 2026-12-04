"""Configuración de entorno sin guardar secretos en el código."""

from __future__ import annotations

import os
import secrets
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./proyecto.db")
# En desarrollo local se genera una clave efímera si no existe .env. En producción
# SECRET_KEY debe definirse explícitamente; el token pierde validez al reiniciar
# mientras se use esta clave efímera.
SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_urlsafe(48)
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_MINUTES = int(os.getenv("ACCESS_TOKEN_MINUTES", "60"))
ENVIRONMENT = os.getenv("ENTORNO", "dev").lower()
if ENVIRONMENT == "production" and not os.getenv("SECRET_KEY"):
    raise RuntimeError("SECRET_KEY es obligatoria cuando ENTORNO=production")
if ENVIRONMENT == "production" and (
    len(SECRET_KEY) < 32 or SECRET_KEY.startswith("REEMPLAZA_ESTO")
):
    raise RuntimeError("SECRET_KEY debe ser privada y tener al menos 32 caracteres en producción")

DEFAULT_CORS_ORIGINS = "http://localhost:5173,http://127.0.0.1:5500"
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", DEFAULT_CORS_ORIGINS).split(",")
    if origin.strip()
]
