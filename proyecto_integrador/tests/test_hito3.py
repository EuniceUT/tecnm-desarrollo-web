"""Hito 3 · Persistencia y OWASP.

Las doce pruebas de la guía (`docs/hito-3.md`): CRUD en base de datos,
persistencia tras reinicio, búsqueda con SQL Injection, rollback de la
operación compuesta y CORS con lista blanca.
"""
from sqlalchemy import select
from sqlalchemy.orm import sessionmaker

from src.db.session import Base, get_db
from src.main import app
from src.models.orm import TableroORM
from src.repositories.tablero_repo import TableroRepositorio
from tests.conftest import registrar_y_token


# ------------------------------------------------- 1 a 7: CRUD persistente
def test_01_crear_principal_y_fila_en_la_base(cliente, encabezados, base_datos):
    """1 · POST /api/tableros -> 201 y la fila existe en la base."""
    r = cliente.post(
        "/api/tableros",
        json={"nombre": "Proyecto integrador", "descripcion": "DAB-2201"},
        headers=encabezados,
    )
    assert r.status_code == 201
    sesion = sessionmaker(bind=base_datos)
    db = sesion()
    try:
        fila = db.execute(
            select(TableroORM).where(TableroORM.nombre == "Proyecto integrador")
        ).scalar_one_or_none()
        assert fila is not None, "la fila no quedó en la base"
        assert fila.usuario_id == 1
    finally:
        db.close()


def test_02_listar_principales(cliente, encabezados):
    """2 · GET /api/tableros -> 200 con lo que hay en la base."""
    cliente.post("/api/tableros", json={"nombre": "Personal"}, headers=encabezados)
    r = cliente.get("/api/tableros", headers=encabezados)
    assert r.status_code == 200
    nombres = [t["nombre"] for t in r.json()]
    assert "Personal" in nombres
    assert "Bienvenida" in nombres  # creada por el registro


def test_03_crear_hijo_bajo_el_padre(cliente, encabezados):
    """3 · POST /api/tableros/{id}/tareas -> 201 con la relación guardada."""
    tablero = cliente.post(
        "/api/tableros", json={"nombre": "Personal"}, headers=encabezados
    ).json()
    r = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "Comprar material", "prioridad": "alta"},
        headers=encabezados,
    )
    assert r.status_code == 201
    assert r.json()["tablero_id"] == tablero["id"]
    assert r.json()["estado"] == "pendiente"


def test_04_padre_inexistente(cliente, encabezados):
    """4 · Crear hijo bajo un padre inexistente -> 404."""
    r = cliente.post(
        "/api/tableros/999/tareas",
        json={"titulo": "Huérfana"},
        headers=encabezados,
    )
    assert r.status_code == 404
    assert r.json()["detail"] == "Tablero no encontrado"


def test_05_hijo_invalido(cliente, encabezados):
    """5 · Hijo con datos inválidos -> 422 (validación de Pydantic)."""
    tablero = cliente.post(
        "/api/tableros", json={"nombre": "Personal"}, headers=encabezados
    ).json()
    r = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "   ", "estado": "inventado"},
        headers=encabezados,
    )
    assert r.status_code == 422


def test_06_eliminar_hijo(cliente, encabezados):
    """6 · DELETE /api/tareas/{id} -> 204 sin contenido."""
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


def test_07_consultar_eliminado(cliente, encabezados):
    """7 · Consultar un hijo eliminado -> 404."""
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


# ------------------------------------------------------ 8: persistencia
def test_08_persistencia_tras_reinicio(cliente, tmp_path):
    """8 · Los datos sobreviven a un reinicio de la aplicación.

    Usa una base en un archivo temporal (como `proyecto.db`): crea datos,
    apaga el "servidor" (dispose del motor) y lo vuelve a encender con una
    base nueva sobre el mismo archivo. Los datos siguen ahí.
    """
    from sqlalchemy import create_engine

    ruta = tmp_path / "reinicio.db"

    def abrir_base():
        motor = create_engine(
            f"sqlite:///{ruta}", connect_args={"check_same_thread": False}
        )
        Base.metadata.create_all(motor)  # en un archivo nuevo crea; en uno existente no toca datos
        sesion = sessionmaker(bind=motor, autoflush=False, expire_on_commit=False)

        def _db():
            db = sesion()
            try:
                yield db
            finally:
                db.close()

        return motor, _db

    # Primer "encendido".
    motor, proveedor = abrir_base()
    app.dependency_overrides[get_db] = proveedor

    encabezados = registrar_y_token(cliente, "persistente")
    r = cliente.post(
        "/api/tableros", json={"nombre": "Sobrevive"}, headers=encabezados
    )
    assert r.status_code == 201

    # "Apagado": se cierra todo. "Encendido": motor nuevo, mismo archivo.
    motor.dispose()
    motor, proveedor = abrir_base()
    app.dependency_overrides[get_db] = proveedor

    # La fila sigue en el archivo de la base de datos.
    db = sessionmaker(bind=motor)()
    try:
        fila = db.execute(
            select(TableroORM).where(TableroORM.nombre == "Sobrevive")
        ).scalar_one_or_none()
        assert fila is not None, "el dato se perdió al reiniciar"
        assert fila.usuario_id is not None
    finally:
        db.close()

    # Y la API (con el token sigue vigente) también lo lee.
    r = cliente.get("/api/tableros", headers=encabezados)
    assert r.status_code == 200
    assert any(t["nombre"] == "Sobrevive" for t in r.json())
    motor.dispose()


# ------------------------------------------- 9 y 10: búsqueda y SQLi
def test_09_busqueda_normal(cliente, encabezados):
    """9 · GET /api/tableros/buscar?texto=integrador -> 200 con resultados."""
    cliente.post(
        "/api/tableros", json={"nombre": "Proyecto integrador"}, headers=encabezados
    )
    cliente.post("/api/tableros", json={"nombre": "Vida personal"}, headers=encabezados)
    r = cliente.get(
        "/api/tableros/buscar", params={"texto": "integrador"}, headers=encabezados
    )
    assert r.status_code == 200
    assert len(r.json()) == 1
    assert r.json()[0]["nombre"] == "Proyecto integrador"


def test_10_payload_de_sqli(cliente, encabezados):
    """10 · `' OR '1'='1` no devuelve toda la tabla (consulta parametrizada)."""
    cliente.post("/api/tableros", json={"nombre": "Uno"}, headers=encabezados)
    cliente.post("/api/tableros", json={"nombre": "Dos"}, headers=encabezados)
    r = cliente.get(
        "/api/tableros/buscar",
        params={"texto": "' OR '1'='1"},
        headers=encabezados,
    )
    assert r.status_code == 200
    # El payload es solo texto para LIKE: no coincide con ningún nombre.
    assert r.json() == [], "el payload de SQLi devolvió datos"


# ------------------------------------- 11: rollback de la operación compuesta
def test_11_rollback_operacion_compuesta(cliente, monkeypatch):
    """11 · Si la 2ª parte del registro falla, la 1ª no queda aplicada.

    El registro crea usuario + tablero "Bienvenida" en una transacción.
    Se fuerza un error en la creación del tablero y se comprueba que el
    usuario tampoco existe (todo-o-nada) y que la respuesta 500 no trae
    trazas internas.
    """
    def _fallar(self, *args, **kwargs):
        raise RuntimeError("fallo simulado de la base de datos")

    monkeypatch.setattr(TableroRepositorio, "crear", _fallar)

    r = cliente.post(
        "/api/registro", json={"usuario": "victima", "password": "clave123"}
    )
    assert r.status_code == 500
    cuerpo = r.json()
    assert cuerpo["detail"] == "Error interno del servidor"
    # Sin trazas ni datos sensibles en la respuesta.
    assert "Traceback" not in str(cuerpo)
    assert "RuntimeError" not in str(cuerpo)

    # La operación fue atómica: el usuario no quedó a medias en la base.
    assert cliente.post(
        "/api/token", json={"usuario": "victima", "password": "clave123"}
    ).status_code == 401

    monkeypatch.undo()
    # Y al volver a intentarlo, el registro completo funciona.
    r = cliente.post(
        "/api/registro", json={"usuario": "victima", "password": "clave123"}
    )
    assert r.status_code == 201


def test_11b_registro_crea_tablero_de_bienvenida(cliente):
    """Complemento: el registro crea el tablero "Bienvenida" en la misma transacción."""
    r = cliente.post(
        "/api/registro", json={"usuario": "nuevo", "password": "clave123"}
    )
    assert r.status_code == 201
    # Login para obtener el token del usuario recién creado.
    r = cliente.post(
        "/api/token", json={"usuario": "nuevo", "password": "clave123"}
    )
    assert r.status_code == 200
    headers = {"Authorization": f"Bearer {r.json()['access_token']}"}
    r = cliente.get("/api/tableros", headers=headers)
    assert r.status_code == 200
    nombres = [t["nombre"] for t in r.json()]
    assert "Bienvenida" in nombres


# ------------------------------------------------------ 12: CORS
def test_12_cors_permitido_y_rechazado(cliente):
    """12 · El preflight solo lleva cabecera CORS en el origen de la lista blanca."""
    origen_ok = "http://localhost:5173"  # debe estar en CORS_ORIGINS
    origen_malo = "https://sitio-malo.ejemplo.com"

    r_ok = cliente.options(
        "/api/tableros",
        headers={
            "Origin": origen_ok,
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "Authorization",
        },
    )
    assert r_ok.status_code in (200, 204)
    assert r_ok.headers.get("access-control-allow-origin") == origen_ok, (
        "el origen permitido no recibió la cabecera CORS"
    )

    r_malo = cliente.options(
        "/api/tableros",
        headers={
            "Origin": origen_malo,
            "Access-Control-Request-Method": "GET",
        },
    )
    assert r_malo.headers.get("access-control-allow-origin") is None, (
        "un origen no autorizado recibió la cabecera CORS"
    )
