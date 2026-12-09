"""Hito 4 · Producto: SPA, Docker y flujo E2E.

Cubre lo pedido en `docs/hito-4.md`:

1. La SPA se sirve en `/` junto con sus estáticos.
2. Flujo E2E completo: registro → login → crear principal → crear hijo →
   listar → eliminar → 401 sin token → 403 sobre recurso ajeno.
3. Errores 401, 403 y 422 con mensaje legible para la interfaz.
4. Contrato de la interfaz: token en `sessionStorage` y manejo visible
   de los códigos de error en `frontend/app.js`.

El Dockerfile no se ejecuta aquí (no hay daemon garantizado en CI); su
contenido se verifica de forma estática para que el build sea reproducible.
"""
from pathlib import Path

from tests.conftest import registrar_y_token

RAIZ = Path(__file__).resolve().parents[1]
FRONTEND = RAIZ / "frontend"


# ------------------------------------------------------------ 1: la SPA existe
def test_01_spa_en_la_raiz(cliente):
    """GET / -> 200 text/html con la página única y su script."""
    r = cliente.get("/")
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/html")
    assert 'id="vista-login"' in r.text
    assert 'id="vista-app"' in r.text
    assert "/static/app.js" in r.text


def test_02_estaticos_y_salud(cliente):
    """Los archivos de la SPA y /health responden; /docs sigue intacto."""
    js = cliente.get("/static/app.js")
    assert js.status_code == 200
    assert "sessionStorage" in js.text

    css = cliente.get("/static/styles.css")
    assert css.status_code == 200
    assert "text/css" in css.headers["content-type"]

    salud = cliente.get("/health")
    assert salud.status_code == 200
    assert salud.json()["status"] == "ok"

    assert cliente.get("/docs").status_code == 200


def test_03_archivos_de_la_spa_en_el_repositorio():
    """La SPA es HTML/CSS/JS vanilla (sin frameworks ni herramientas de build)."""
    for nombre in ("index.html", "styles.css", "app.js"):
        assert (FRONTEND / nombre).is_file(), f"falta frontend/{nombre}"

    html = (FRONTEND / "index.html").read_text(encoding="utf-8")
    assert "react" not in html.lower()
    assert "vue" not in html.lower()
    assert "node_modules" not in html

    js = (FRONTEND / "app.js").read_text(encoding="utf-8")
    # Requisitos de la interfaz: token en memoria/sessionStorage, fetch y
    # manejo visible de 401, 403 y 422.
    assert "sessionStorage" in js
    assert "localStorage.setItem" not in js and "localStorage.getItem" not in js, (
        "el token no debe vivir en localStorage"
    )
    assert "fetch(" in js
    assert "401" in js and "403" in js and "422" in js


# ------------------------------------------------- 4: contenedor reproducible
def test_04_dockerfile_cumple_las_reglas():
    """Dockerfile: versión fija, dependencias antes del código, sin root."""
    dockerfile = (RAIZ / "Dockerfile").read_text(encoding="utf-8")

    assert "FROM python:3.12-slim" in dockerfile, "versión fija de Python slim"
    assert dockerfile.index("COPY requirements.txt") < dockerfile.index(
        "COPY src ./src"
    ), "las dependencias se instalan antes de copiar el código"
    assert "USER appuser" in dockerfile, "el contenedor no corre como root"
    assert "--host 0.0.0.0" in dockerfile
    assert "0.0.0.0" in dockerfile and "8000" in dockerfile

    # Ni el Dockerfile ni el ignore dejan entrar secretos.
    assert "COPY .env" not in dockerfile
    ignorados = (RAIZ / ".dockerignore").read_text(encoding="utf-8")
    assert ".env" in ignorados
    assert "*.db" in ignorados

    # Sin CRLF en el Dockerfile: el CMD `sh -c` fallaría con "\r: command not found".
    atributos = (RAIZ / ".gitattributes").read_text(encoding="utf-8")
    assert "Dockerfile text eol=lf" in atributos


def test_05_variables_de_entorno_documentadas():
    """.env.example documenta las variables sin valores reales de producción."""
    ejemplo = (RAIZ / ".env.example").read_text(encoding="utf-8")
    for variable in ("DATABASE_URL=", "SECRET_KEY=", "ENTORNO=", "PORT="):
        assert variable in ejemplo, f"falta {variable} en .env.example"
    gitignore = (RAIZ / ".gitignore").read_text(encoding="utf-8")
    assert ".env" in gitignore
    assert "*.db" in gitignore


# ------------------------------------------------------------- 6: flujo E2E
def test_06_flujo_e2e_completo(cliente):
    """Registro → login → principal → hijo → listar → eliminar → 401 → 403."""
    # 1 · Registro
    r = cliente.post(
        "/api/registro", json={"usuario": "e2e", "password": "clave123"}
    )
    assert r.status_code == 201, r.text
    assert r.json()["rol"] == "user"

    # 2 · Login
    r = cliente.post("/api/token", json={"usuario": "e2e", "password": "clave123"})
    assert r.status_code == 200, r.text
    token = r.json()["access_token"]
    auth = {"Authorization": f"Bearer {token}"}

    # 3 · Crear registro principal
    r = cliente.post(
        "/api/tableros", json={"nombre": "Tablero E2E"}, headers=auth
    )
    assert r.status_code == 201, r.text
    tablero_id = r.json()["id"]

    # 4 · Crear hijo y listar
    r = cliente.post(
        f"/api/tableros/{tablero_id}/tareas",
        json={"titulo": "Tarea E2E", "prioridad": "alta"},
        headers=auth,
    )
    assert r.status_code == 201, r.text
    tarea_id = r.json()["id"]

    r = cliente.get(f"/api/tableros/{tablero_id}/tareas", headers=auth)
    assert r.status_code == 200
    assert [t["id"] for t in r.json()] == [tarea_id]

    # 5 · Eliminar hijo y verificar la lista sin él
    r = cliente.delete(f"/api/tareas/{tarea_id}", headers=auth)
    assert r.status_code == 204
    r = cliente.get(f"/api/tableros/{tablero_id}/tareas", headers=auth)
    assert r.status_code == 200
    assert r.json() == []

    # 6 · Acceso sin token -> 401
    r = cliente.get("/api/tableros")
    assert r.status_code == 401
    assert "detail" in r.json()

    # 7 · Recurso ajeno -> 403 (otro usuario intenta borrar una tarea mía)
    r = cliente.post(
        f"/api/tableros/{tablero_id}/tareas",
        json={"titulo": "Tarea protegida"},
        headers=auth,
    )
    tarea_protegida = r.json()["id"]
    invasor = registrar_y_token(cliente, "invasor")
    r = cliente.delete(f"/api/tareas/{tarea_protegida}", headers=invasor)
    assert r.status_code == 403
    assert "permiso" in r.json()["detail"].lower()


# ------------------------------------------- 5: errores que muestra la interfaz
def test_07_errores_401_403_422_legibles(cliente):
    """Cada código controlado llega con un mensaje que la SPA puede mostrar."""
    # 401 · sin token y con token basura
    r = cliente.get("/api/tableros")
    assert r.status_code == 401
    assert r.json()["detail"] == "Falta el token de acceso"

    r = cliente.get(
        "/api/tableros", headers={"Authorization": "Bearer no-es-un-jwt"}
    )
    assert r.status_code == 401

    # 401 · credenciales incorrectas (lo usa el formulario de login)
    r = cliente.post(
        "/api/token", json={"usuario": "nadie", "password": "incorrecta"}
    )
    assert r.status_code == 401

    # 422 · validación de Pydantic: `detail` es una lista con `loc` y `msg`
    headers = registrar_y_token(cliente, "validador")
    r = cliente.post(
        "/api/tableros", json={"nombre": ""}, headers=headers
    )
    assert r.status_code == 422
    detalle = r.json()["detail"]
    assert isinstance(detalle, list) and detalle
    assert {"loc", "msg", "type"} <= set(detalle[0])

    # 403 · recurso ajeno
    headers = registrar_y_token(cliente, "dueno")
    tablero = cliente.post(
        "/api/tableros", json={"nombre": "Privado"}, headers=headers
    ).json()
    tarea = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "Secreto"},
        headers=headers,
    ).json()
    otro = registrar_y_token(cliente, "otro")
    r = cliente.delete(f"/api/tareas/{tarea['id']}", headers=otro)
    assert r.status_code == 403
    assert isinstance(r.json()["detail"], str)
