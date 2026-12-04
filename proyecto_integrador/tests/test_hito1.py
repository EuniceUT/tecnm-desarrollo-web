"""Ocho pruebas HTTP del contrato definido en el Hito 1."""


def test_crear_tablero_valido_devuelve_201_id_y_conteo(client, auth_headers):
    contract = client.get("/openapi.json").json()
    assert contract["info"]["version"] == "0.3.0"
    assert "TableroOut" in contract["components"]["schemas"]
    assert "TareaOut" in contract["components"]["schemas"]
    assert client.get("/health").json() == {"status": "ok"}
    response = client.post(
        "/api/tableros", json={"nombre": "Proyecto web"}, headers=auth_headers()
    )
    assert response.status_code == 201
    assert response.json()["id"] > 0
    assert response.json()["total_tareas"] == 0


def test_tablero_invalido_devuelve_422_con_sobre_uniforme(client, auth_headers):
    response = client.post("/api/tableros", json={"nombre": "   "}, headers=auth_headers())
    assert response.status_code == 422
    assert response.json()["error"]["codigo"] == "VALIDACION"
    assert response.json()["error"]["detalles"]


def test_listar_tableros_devuelve_lista_del_usuario(client, auth_headers, create_board):
    create_board("Plan académico")
    response = client.get("/api/tableros", headers=auth_headers())
    assert response.status_code == 200
    assert [board["nombre"] for board in response.json()["tableros"]] == ["Plan académico"]


def test_crear_tarea_valida_devuelve_201(client, auth_headers, create_board):
    board = create_board()
    response = client.post(
        f"/api/tableros/{board['id']}/tareas",
        json={"titulo": "Preparar OpenAPI", "prioridad": "alta"},
        headers=auth_headers(),
    )
    assert response.status_code == 201
    assert response.json()["titulo"] == "Preparar OpenAPI"


def test_crear_tarea_en_tablero_inexistente_devuelve_404(client, auth_headers):
    response = client.post(
        "/api/tableros/99999/tareas", json={"titulo": "Imposible"}, headers=auth_headers()
    )
    assert response.status_code == 404
    assert response.json()["error"]["codigo"] == "NO_ENCONTRADO"


def test_listar_tareas_devuelve_envoltorio_y_contenido(client, auth_headers, create_board):
    board = create_board()
    client.post(
        f"/api/tableros/{board['id']}/tareas",
        json={"titulo": "Escribir documentación"},
        headers=auth_headers(),
    )
    response = client.get(f"/api/tableros/{board['id']}/tareas", headers=auth_headers())
    assert response.status_code == 200
    assert response.json()["tareas"][0]["titulo"] == "Escribir documentación"


def test_eliminar_tarea_y_consultarla_devuelve_204_y_404(client, auth_headers, create_board):
    board = create_board()
    task = client.post(
        f"/api/tableros/{board['id']}/tareas",
        json={"titulo": "Terminar tarea"},
        headers=auth_headers(),
    ).json()
    deleted = client.delete(f"/api/tareas/{task['id']}", headers=auth_headers())
    missing = client.get(f"/api/tareas/{task['id']}", headers=auth_headers())
    assert deleted.status_code == 204
    assert missing.status_code == 404


def test_verbo_no_permitido_devuelve_405_y_no_404(client, auth_headers):
    response = client.patch("/api/tareas/1", json={"titulo": "Cambio"}, headers=auth_headers())
    assert response.status_code == 405
    assert response.json()["error"]["codigo"] == "METODO_NO_PERMITIDO"
