"""Doce pruebas de persistencia, transacciones y controles OWASP del Hito 3."""

import pytest
from sqlalchemy import func, select, create_engine
from sqlalchemy.orm import sessionmaker

from src.models import Tablero, Tarea
from src.repositories.sqlalchemy_repository import SQLAlchemyRepository
from src.schemas.tasks import TareaCreate
from src.services.project import ProjectService


def test_tablero_se_conserva_al_abrir_una_conexion_nueva(
    client, auth_headers, create_board, test_engine
):
    board = create_board("Persistente")
    test_engine.dispose()
    restarted_engine = create_engine(test_engine.url)
    try:
        with sessionmaker(bind=restarted_engine)() as restarted_session:
            persisted = restarted_session.get(Tablero, board["id"])
            assert persisted is not None
            assert persisted.nombre == "Persistente"
    finally:
        restarted_engine.dispose()


def test_listar_tableros_lee_la_persistencia(client, auth_headers, create_board):
    create_board("Base de datos")
    response = client.get("/api/tableros", headers=auth_headers())
    assert [item["nombre"] for item in response.json()["tableros"]] == ["Base de datos"]


def test_crear_tarea_actualiza_contador_en_la_misma_transaccion(
    client, auth_headers, create_board
):
    board = create_board()
    response = client.post(
        f"/api/tableros/{board['id']}/tareas",
        json={"titulo": "Tarea transaccional"},
        headers=auth_headers(),
    )
    assert response.status_code == 201
    updated_board = client.get("/api/tableros", headers=auth_headers()).json()["tableros"][0]
    assert updated_board["total_tareas"] == 1


def test_padre_inexistente_devuelve_404(client, auth_headers):
    response = client.get("/api/tableros/40404/tareas", headers=auth_headers())
    assert response.status_code == 404


def test_tarea_invalida_devuelve_422(client, auth_headers, create_board):
    board = create_board()
    response = client.post(
        f"/api/tableros/{board['id']}/tareas",
        json={"titulo": "", "estado": "bloqueada"},
        headers=auth_headers(),
    )
    assert response.status_code == 422
    assert response.json()["error"]["codigo"] == "VALIDACION"


def test_eliminar_tarea_persistente_la_quita_y_actualiza_contador(
    client, auth_headers, create_board
):
    board = create_board()
    task = client.post(
        f"/api/tableros/{board['id']}/tareas", json={"titulo": "Eliminar"}, headers=auth_headers()
    ).json()
    assert client.delete(f"/api/tareas/{task['id']}", headers=auth_headers()).status_code == 204
    assert client.get(f"/api/tareas/{task['id']}", headers=auth_headers()).status_code == 404
    assert client.get("/api/tableros", headers=auth_headers()).json()["tableros"][0][
        "total_tareas"
    ] == 0


def test_datos_siguen_disponibles_en_una_solicitud_nueva(client, auth_headers, create_board):
    board = create_board("Sobrevive al reinicio de sesión")
    response = client.get(f"/api/tableros/{board['id']}/tareas", headers=auth_headers())
    assert response.status_code == 200
    assert response.json() == {"tareas": []}


def test_busqueda_normal_devuelve_coincidencias(client, auth_headers, create_board):
    create_board("Plan académico")
    create_board("Entrega final")
    response = client.get("/api/tableros/buscar?texto=acad", headers=auth_headers())
    assert response.status_code == 200
    assert [item["nombre"] for item in response.json()["tableros"]] == ["Plan académico"]


def test_payload_sqli_no_se_interpreta_como_sql(client, auth_headers, create_board):
    create_board("Privado")
    payload = "%27%20OR%20%271%27=%271"
    response = client.get(f"/api/tableros/buscar?texto={payload}", headers=auth_headers())
    assert response.status_code == 200
    assert response.json()["tableros"] == []


def test_falla_de_segunda_escritura_revierte_tarea_y_contador(db_session, create_board):
    board_json = create_board()
    actor = db_session.execute(select(Tablero)).scalar_one().propietario
    repository = SQLAlchemyRepository(db_session)
    service = ProjectService(repository)

    def fail_increment(_board):
        raise RuntimeError("fallo simulado al actualizar el contador")

    repository.incrementar_contador_tareas = fail_increment
    with pytest.raises(RuntimeError, match="fallo simulado"):
        service.create_task(
            tablero_id=board_json["id"],
            data=TareaCreate(titulo="Debe revertirse"),
            actor=actor,
        )
    db_session.rollback()
    count = db_session.scalar(select(func.count(Tarea.id)))
    persisted_board = db_session.get(Tablero, board_json["id"])
    assert count == 0
    assert persisted_board.total_tareas == 0


def test_cors_permite_origen_configurado(client):
    response = client.options(
        "/api/tableros",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "authorization,content-type",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"


def test_cors_no_autoriza_origen_no_configurado(client):
    response = client.options(
        "/api/tableros",
        headers={
            "Origin": "https://origen-no-autorizado.example",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers
