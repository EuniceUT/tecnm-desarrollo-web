"""Hito 1 · Contrato y mock (adaptado al Hito 2: las rutas piden JWT).

Ocho pruebas HTTP: casos felices, validación, errores semánticos (404)
y método no permitido (405).
"""


def test_01_crear_tablero_valido(cliente, encabezados):
    """POST /api/tableros con datos válidos responde 201."""
    r = cliente.post(
        "/api/tableros",
        json={"nombre": "Proyecto integrador", "descripcion": "Curso DAB-2201"},
        headers=encabezados,
    )
    assert r.status_code == 201
    cuerpo = r.json()
    assert cuerpo["nombre"] == "Proyecto integrador"
    assert cuerpo["usuario_id"] == 1
    assert "id" in cuerpo


def test_02_crear_tablero_invalido(cliente, encabezados):
    """POST /api/tableros con nombre vacío responde 422 (validación de Pydantic)."""
    r = cliente.post(
        "/api/tableros", json={"nombre": "   "}, headers=encabezados
    )
    assert r.status_code == 422


def test_03_listar_tableros(cliente, encabezados):
    """GET /api/tableros responde 200 con la lista de los míos."""
    cliente.post(
        "/api/tableros", json={"nombre": "Personal"}, headers=encabezados
    )
    r = cliente.get("/api/tableros", headers=encabezados)
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    nombres = [t["nombre"] for t in r.json()]
    # "Bienvenida" la crea el registro (Hito 3); "Personal" la crea esta prueba.
    assert "Personal" in nombres
    assert all(t["usuario_id"] == 1 for t in r.json())


def test_04_crear_tarea_valida(cliente, encabezados):
    """POST /api/tableros/{id}/tareas responde 201 con estado por defecto."""
    tablero = cliente.post(
        "/api/tableros", json={"nombre": "Personal"}, headers=encabezados
    ).json()
    r = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "Comprar material"},
        headers=encabezados,
    )
    assert r.status_code == 201
    cuerpo = r.json()
    assert cuerpo["titulo"] == "Comprar material"
    assert cuerpo["estado"] == "pendiente"
    assert cuerpo["prioridad"] == "media"


def test_05_tarea_en_tablero_inexistente(cliente, encabezados):
    """Crear una tarea en un tablero que no existe responde 404."""
    r = cliente.post(
        "/api/tableros/999/tareas",
        json={"titulo": "Huérfana"},
        headers=encabezados,
    )
    assert r.status_code == 404
    assert r.json()["detail"] == "Tablero no encontrado"


def test_06_eliminar_tarea(cliente, encabezados):
    """DELETE /api/tareas/{id} responde 204 sin contenido."""
    tablero = cliente.post(
        "/api/tableros", json={"nombre": "Personal"}, headers=encabezados
    ).json()
    tarea = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "Borrar"},
        headers=encabezados,
    ).json()
    r = cliente.delete(f"/api/tareas/{tarea['id']}", headers=encabezados)
    assert r.status_code == 204
    assert r.content == b""


def test_07_obtener_tarea_eliminada(cliente, encabezados):
    """Consultar una tarea eliminada responde 404."""
    tablero = cliente.post(
        "/api/tableros", json={"nombre": "Personal"}, headers=encabezados
    ).json()
    tarea = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "Efímera"},
        headers=encabezados,
    ).json()
    cliente.delete(f"/api/tareas/{tarea['id']}", headers=encabezados)
    r = cliente.get(f"/api/tareas/{tarea['id']}", headers=encabezados)
    assert r.status_code == 404
    assert r.json()["detail"] == "Tarea no encontrada"


def test_08_metodo_no_permitido(cliente, encabezados):
    """DELETE sobre la colección de tableros no está definido: 405."""
    r = cliente.delete("/api/tableros", headers=encabezados)
    assert r.status_code == 405
