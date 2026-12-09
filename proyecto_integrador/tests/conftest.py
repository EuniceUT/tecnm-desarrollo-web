"""Compartidos de las pruebas.

Cada prueba usa su propia base SQLite en memoria (sobrescribe `get_db`),
así que los tests no tocan `proyecto.db` y quedan aislados entre sí.

Nota: `Base.metadata.create_all` se usa SOLO aquí para preparar el esquema
en memoria rápido; el esquema de producción lo crea la migración de Alembic
(`alembic upgrade head`), que está probada en `tests/test_hito3.py`.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.core.security import hash_password
from src.db.session import Base, get_db
from src.main import app
from src.models.orm import UsuarioORM


@pytest.fixture()
def base_datos():
    """Motor SQLite en memoria con el esquema creado para una prueba."""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture()
def cliente(base_datos):
    """Cliente HTTP con sesión propia por petición sobre la BD de la prueba.

    `raise_server_exceptions=False` permite ver las respuestas 500 reales
    (el manejo global de errores del Hito 3).
    """
    sesion = sessionmaker(bind=base_datos, autoflush=False, expire_on_commit=False)

    def _db():
        db = sesion()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = _db
    with TestClient(app, raise_server_exceptions=False) as cliente_actual:
        yield cliente_actual
    app.dependency_overrides.clear()


@pytest.fixture()
def encabezados(cliente) -> dict:
    """Usuario `amanda` registrado y logueado; devuelve sus encabezados con JWT."""
    r = cliente.post(
        "/api/registro", json={"usuario": "amanda", "password": "secreta123"}
    )
    assert r.status_code == 201, r.text
    r = cliente.post(
        "/api/token", json={"usuario": "amanda", "password": "secreta123"}
    )
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


@pytest.fixture()
def encabezados_admin(cliente, base_datos) -> dict:
    """Usuario administrador `root` insertado directo en la BD; devuelve sus headers JWT."""
    sesion = sessionmaker(bind=base_datos, autoflush=False, expire_on_commit=False)
    db = sesion()
    try:
        db.add(
            UsuarioORM(
                usuario="root", password_hash=hash_password("admin123"), rol="admin"
            )
        )
        db.commit()
    finally:
        db.close()
    r = cliente.post("/api/token", json={"usuario": "root", "password": "admin123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def registrar_y_token(cliente, usuario: str, password: str = "clave123") -> dict:
    """Ayudante para las pruebas: registra un usuario y devuelve sus encabezados."""
    r = cliente.post(
        "/api/registro", json={"usuario": usuario, "password": password}
    )
    assert r.status_code == 201, r.text
    r = cliente.post("/api/token", json={"usuario": usuario, "password": password})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}
