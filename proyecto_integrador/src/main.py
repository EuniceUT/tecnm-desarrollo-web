"""Proyecto Integrador · Dominio Tablero → Tarea.

Hito 3: persistencia con SQLite + SQLAlchemy + Alembic, operación
transaccional, CORS con lista blanca y errores sin trazas internas.
Hito 4: SPA de una página servida por la propia API en `/`.
"""
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from .core.config import obtener_config
from .core.errores import ErrorNegocio
from .routers import auth, health, tableros, tareas

# La SPA vive en `frontend/` y se sirve desde la misma API (un solo origen).
CARPETA_FRONTEND = Path(__file__).resolve().parent.parent / "frontend"

app = FastAPI(
    title="API Tablero → Tarea",
    version="1.0.0",
    summary="Proyecto Integrador · Desarrollo de Aplicaciones Web (DAB-2201)",
    description=(
        "API con dos entidades relacionadas (Tablero 1 → N Tarea) y un usuario. "
        "Permite registrar usuarios, iniciar sesión con JWT, registrar tableros, "
        "crear tareas dentro de ellos, consultar, buscar, filtrar por estado y "
        "eliminar.  \n"
        "**Hito 3:** datos en SQLite con SQLAlchemy y migración Alembic, "
        "transacción con rollback en el registro, CORS con lista blanca y "
        "consultas parametrizadas (OWASP).  \n"
        "**Hito 4:** interfaz SPA en `/` (HTML/CSS/JS vanilla) y contenedor "
        "Docker listo para desplegar."
    ),
    openapi_tags=[
        {"name": "Salud", "description": "Estado del servicio."},
        {"name": "Autenticación", "description": "Registro de usuarios y login con JWT."},
        {"name": "Tableros", "description": "CRUD de la entidad principal."},
        {"name": "Tareas", "description": "Entidad secundaria (hijos de un tablero)."},
    ],
)

# CORS con lista blanca: nunca '*' (regla de seguridad de la guía).
_config = obtener_config()
app.add_middleware(
    CORSMiddleware,
    allow_origins=_config.origenes_cors,
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(health.router)
app.include_router(auth.router)
app.include_router(tableros.router)
app.include_router(tareas.router)

# ------------------------------------------------------- SPA del Hito 4
# Se registran después de las rutas de la API para no ocultar /api, /docs
# ni /health; el montaje de /static solo responde a los archivos estáticos.
app.mount("/static", StaticFiles(directory=CARPETA_FRONTEND), name="static")


@app.get("/", include_in_schema=False)
def spa() -> FileResponse:
    """Sirve la página única (login, listas, formularios y eliminar)."""
    return FileResponse(CARPETA_FRONTEND / "index.html")


@app.exception_handler(ErrorNegocio)
async def manejar_error_negocio(request: Request, exc: ErrorNegocio) -> JSONResponse:
    """Convierte los errores de negocio en respuestas JSON sin trazas internas."""
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.mensaje})


@app.exception_handler(Exception)
async def manejar_error_interno(request: Request, exc: Exception) -> JSONResponse:
    """Error 500 genérico: mensaje fijo, sin trazas ni datos sensibles."""
    return JSONResponse(
        status_code=500, content={"detail": "Error interno del servidor"}
    )
