from collections.abc import Generator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import delete, create_engine
from sqlalchemy.orm import Session, sessionmaker

from src.core.database import get_session
from src.core.security import create_access_token, hash_password
from src.main import app
from src.models import Tablero, Tarea, Usuario

PROJECT_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def test_engine(tmp_path_factory):
    database_path = tmp_path_factory.mktemp("integration-db") / "tests.sqlite"
    database_url = f"sqlite:///{database_path.as_posix()}"
    config = Config(str(PROJECT_ROOT / "alembic.ini"))
    config.set_main_option("script_location", str(PROJECT_ROOT / "migrations"))
    config.set_main_option("sqlalchemy.url", database_url)
    command.upgrade(config, "head")
    engine = create_engine(database_url, connect_args={"check_same_thread": False})
    yield engine
    engine.dispose()


@pytest.fixture
def db_session(test_engine) -> Generator[Session, None, None]:
    factory = sessionmaker(bind=test_engine, autoflush=False, expire_on_commit=False)
    session = factory()
    session.execute(delete(Tarea))
    session.execute(delete(Tablero))
    session.execute(delete(Usuario))
    alice = Usuario(
        usuario="alice", password_hash=hash_password("alice-secure-password"), rol="user"
    )
    bob = Usuario(usuario="bob", password_hash="unused-test-hash", rol="user")
    admin = Usuario(usuario="admin", password_hash="unused-test-hash", rol="admin")
    session.add_all([alice, bob, admin])
    session.commit()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


@pytest.fixture
def client(db_session, test_engine):
    factory = sessionmaker(bind=test_engine, autoflush=False, expire_on_commit=False)

    def override_get_session():
        session = factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    app.dependency_overrides[get_session] = override_get_session
    with TestClient(app, raise_server_exceptions=False) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def auth_headers(db_session):
    def headers_for(username: str = "alice") -> dict[str, str]:
        user = db_session.query(Usuario).filter_by(usuario=username).one()
        token = create_access_token(user_id=user.id, role=user.rol)
        return {"Authorization": f"Bearer {token}"}

    return headers_for


@pytest.fixture
def create_board(client, auth_headers):
    def make_board(name: str = "Proyecto web", username: str = "alice") -> dict:
        response = client.post(
            "/api/tableros", json={"nombre": name}, headers=auth_headers(username)
        )
        assert response.status_code == 201, response.text
        return response.json()

    return make_board
