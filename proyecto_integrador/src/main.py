"""Aplicación FastAPI para los hitos 1–3 del Proyecto Integrador."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from src.core.config import CORS_ORIGINS
from src.routers.api import router as api_router
from src.services.project import (
    DuplicateUserError,
    ForbiddenActionError,
    InvalidCredentialsError,
    MissingResourceError,
)

app = FastAPI(
    title="Tablero y Tarea API",
    version="0.3.0",
    description=(
        "API REST para organizar tableros y tareas. Incluye validación, autenticación JWT, "
        "roles, persistencia SQLite y búsqueda segura."
    ),
    contact={"name": "Equipo del Proyecto Integrador"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.exception_handler(DuplicateUserError)
async def duplicate_user_handler(_request: Request, _exc: DuplicateUserError):
    return JSONResponse(
        status_code=409,
        content={"error": {"codigo": "CONFLICTO", "mensaje": "El nombre de usuario ya existe"}},
    )


@app.exception_handler(InvalidCredentialsError)
async def invalid_credentials_handler(_request: Request, _exc: InvalidCredentialsError):
    return JSONResponse(
        status_code=401,
        headers={"WWW-Authenticate": "Bearer"},
        content={"error": {"codigo": "NO_AUTORIZADO", "mensaje": "Credenciales incorrectas"}},
    )


@app.exception_handler(MissingResourceError)
async def missing_resource_handler(_request: Request, _exc: MissingResourceError):
    return JSONResponse(
        status_code=404,
        content={"error": {"codigo": "NO_ENCONTRADO", "mensaje": "El recurso no existe"}},
    )


@app.exception_handler(ForbiddenActionError)
async def forbidden_action_handler(_request: Request, _exc: ForbiddenActionError):
    return JSONResponse(
        status_code=403,
        content={"error": {"codigo": "PROHIBIDO", "mensaje": "No tienes acceso a este recurso"}},
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(_request: Request, exc: RequestValidationError):
    details = [
        {"campo": ".".join(str(part) for part in error["loc"][1:]), "mensaje": error["msg"]}
        for error in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "codigo": "VALIDACION",
                "mensaje": "Los datos enviados no son válidos",
                "detalles": details,
            }
        },
    )


@app.exception_handler(StarletteHTTPException)
async def http_error_handler(_request: Request, exc: StarletteHTTPException):
    codes = {
        401: "NO_AUTORIZADO",
        403: "PROHIBIDO",
        404: "NO_ENCONTRADO",
        405: "METODO_NO_PERMITIDO",
        409: "CONFLICTO",
    }
    message = exc.detail if isinstance(exc.detail, str) else "La solicitud no pudo completarse"
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={
            "error": {
                "codigo": codes.get(exc.status_code, "ERROR_HTTP"),
                "mensaje": message,
            }
        },
    )


@app.exception_handler(Exception)
async def unexpected_error_handler(_request: Request, _exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"error": {"codigo": "ERROR_INTERNO", "mensaje": "Ocurrió un error interno"}},
    )


@app.get("/health", tags=["salud"], summary="Comprobar el estado del servicio")
def health():
    return {"status": "ok"}


app.include_router(api_router)
