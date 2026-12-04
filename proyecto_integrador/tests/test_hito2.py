"""Diez pruebas HTTP de capas, registro, JWT y autorización del Hito 2."""


def test_registro_valido_no_expone_password_ni_hash(client):
    response = client.post(
        "/api/registro",
        json={"usuario": "carla", "password": "carla-secure-password", "rol": "admin"},
    )
    assert response.status_code == 201
    assert response.json()["usuario"] == "carla"
    assert response.json()["rol"] == "user"
    assert "password" not in response.json()
    assert "password_hash" not in response.json()


def test_registro_duplicado_devuelve_409(client):
    payload = {"usuario": "diana", "password": "diana-secure-password"}
    assert client.post("/api/registro", json=payload).status_code == 201
    response = client.post("/api/registro", json=payload)
    assert response.status_code == 409
    assert response.json()["error"]["codigo"] == "CONFLICTO"


def test_login_correcto_devuelve_token_jwt(client):
    response = client.post(
        "/api/token", json={"usuario": "alice", "password": "alice-secure-password"}
    )
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["expires_in"] > 0
    assert response.json()["access_token"].count(".") == 2


def test_login_incorrecto_devuelve_401(client):
    response = client.post("/api/token", json={"usuario": "alice", "password": "incorrecta"})
    assert response.status_code == 401


def test_ruta_protegida_con_token_devuelve_200(client, auth_headers):
    response = client.get("/api/tableros", headers=auth_headers())
    assert response.status_code == 200


def test_ruta_protegida_sin_token_devuelve_401(client):
    response = client.get("/api/tableros")
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"


def test_token_alterado_devuelve_401(client, auth_headers):
    token = auth_headers()["Authorization"].removeprefix("Bearer ")
    header, payload, signature = token.split(".")
    first_char = "a" if signature[0] != "a" else "b"
    changed = f"{header}.{payload}.{first_char}{signature[1:]}"
    response = client.get("/api/tableros", headers={"Authorization": f"Bearer {changed}"})
    assert response.status_code == 401


def test_dueno_puede_eliminar_su_tarea(client, auth_headers, create_board):
    board = create_board()
    task = client.post(
        f"/api/tableros/{board['id']}/tareas", json={"titulo": "Propia"}, headers=auth_headers()
    ).json()
    response = client.delete(f"/api/tareas/{task['id']}", headers=auth_headers())
    assert response.status_code == 204


def test_otro_usuario_no_puede_eliminar_tarea_ajena(client, auth_headers, create_board):
    board = create_board()
    task = client.post(
        f"/api/tableros/{board['id']}/tareas", json={"titulo": "Privada"}, headers=auth_headers()
    ).json()
    response = client.delete(f"/api/tareas/{task['id']}", headers=auth_headers("bob"))
    assert response.status_code == 403
    assert response.json()["error"]["codigo"] == "PROHIBIDO"


def test_admin_lista_todos_los_tableros(client, auth_headers, create_board):
    create_board("Tablero de Alice", "alice")
    create_board("Tablero del admin", "admin")
    response = client.get("/api/tableros", headers=auth_headers("admin"))
    assert response.status_code == 200
    assert len(response.json()["tableros"]) == 2
