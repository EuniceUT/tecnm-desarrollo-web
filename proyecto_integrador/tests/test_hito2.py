"""Hito 2 · Capas y seguridad.

Diez pruebas: registro, login JWT, rutas protegidas (401), aislamiento
entre usuarios y autorización de borrado (403 / rol admin).
"""
from tests.conftest import registrar_y_token


def test_01_registro_valido(cliente):
    """POST /api/registro crea el usuario sin exponer el hash de la contraseña."""
    r = cliente.post(
        "/api/registro", json={"usuario": "carlos", "password": "clave123456"}
    )
    assert r.status_code == 201
    cuerpo = r.json()
    assert cuerpo["usuario"] == "carlos"
    assert cuerpo["rol"] == "user"
    assert "password_hash" not in cuerpo
    assert "password" not in cuerpo


def test_02_registro_duplicado(cliente, encabezados):
    """Registrar un usuario que ya existe responde 409."""
    r = cliente.post(
        "/api/registro", json={"usuario": "amanda", "password": "otraclave"}
    )
    assert r.status_code == 409
    assert r.json()["detail"] == "El usuario ya existe"


def test_03_registro_invalido(cliente):
    """Usuario o contraseña fuera de las reglas responde 422."""
    r = cliente.post(
        "/api/registro", json={"usuario": "ab", "password": "12345"}
    )
    assert r.status_code == 422


def test_04_login_correcto(cliente):
    """POST /api/token devuelve un token JWT con token_type bearer."""
    cliente.post(
        "/api/registro", json={"usuario": "diego", "password": "clave123"}
    )
    r = cliente.post(
        "/api/token", json={"usuario": "diego", "password": "clave123"}
    )
    assert r.status_code == 200
    cuerpo = r.json()
    assert cuerpo["token_type"] == "bearer"
    assert len(cuerpo["access_token"]) > 20


def test_05_login_incorrecto(cliente, encabezados):
    """Contraseña incorrecta responde 401 con el mismo mensaje que usuario inexistente."""
    r = cliente.post(
        "/api/token", json={"usuario": "amanda", "password": "mala123"}
    )
    assert r.status_code == 401
    assert r.json()["detail"] == "Usuario o contraseña incorrectos"


def test_06_tableros_sin_token(cliente):
    """Acceder a una ruta protegida sin token responde 401."""
    r = cliente.get("/api/tableros")
    assert r.status_code == 401


def test_07_tableros_con_token(cliente, encabezados):
    """Con token válido, GET /api/tableros responde 200 con sus tableros."""
    r = cliente.get("/api/tableros", headers=encabezados)
    assert r.status_code == 200
    # El registro dejó el tablero "Bienvenida" (operación compuesta del Hito 3).
    nombres = [t["nombre"] for t in r.json()]
    assert "Bienvenida" in nombres


def test_08_usuario_solo_ve_sus_tableros(cliente, encabezados):
    """Cada usuario solo ve sus tableros (aislamiento entre usuarios)."""
    cliente.post(
        "/api/tableros", json={"nombre": "Tablero de amanda"}, headers=encabezados
    )
    otros = registrar_y_token(cliente, "barbara")
    r = cliente.get("/api/tableros", headers=otros)
    assert r.status_code == 200
    # Barbara ve sus propios tableros (su "Bienvenida"), nunca los de Amanda.
    nombres = [t["nombre"] for t in r.json()]
    assert "Tablero de amanda" not in nombres
    assert "Bienvenida" in nombres


def test_09_admin_ve_todos_los_tableros(cliente, encabezados, encabezados_admin):
    """El rol `admin` ve los tableros de todos los usuarios (RBAC)."""
    cliente.post(
        "/api/tableros", json={"nombre": "Tablero de amanda"}, headers=encabezados
    )
    r = cliente.get("/api/tableros", headers=encabezados_admin)
    assert r.status_code == 200
    nombres = [t["nombre"] for t in r.json()]
    assert "Tablero de amanda" in nombres


def test_10_eliminar_tarea_ajena_prohibido(cliente, encabezados):
    """Borrar la tarea de otro usuario responde 403 y la tarea sigue viva."""
    tablero = cliente.post(
        "/api/tableros", json={"nombre": "Privado"}, headers=encabezados
    ).json()
    tarea = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "Secreta"},
        headers=encabezados,
    ).json()
    otros = registrar_y_token(cliente, "barbara")

    r = cliente.delete(f"/api/tareas/{tarea['id']}", headers=otros)
    assert r.status_code == 403
    assert r.json()["detail"] == "No tienes permiso para eliminar esta tarea"

    # La tarea no se borró: su dueña todavía puede consultarla.
    r = cliente.get(f"/api/tareas/{tarea['id']}", headers=encabezados)
    assert r.status_code == 200
