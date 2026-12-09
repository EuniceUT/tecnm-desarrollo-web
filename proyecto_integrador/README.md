# Pantera: Tableros y Tareas

API REST para que estudiantes organicen proyectos y dividan su trabajo en tareas. Cada tablero pertenece a una cuenta; solo su dueña o un administrador puede consultarlo. El sistema valida las entradas, protege las contraseñas, conserva los cambios en SQLite y permite buscar tableros sin ejecutar como SQL el texto recibido.

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201) · Tecnológico Nacional de México, Campus Cancún

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero → Tarea

**Repositorio:** [tecnm-desarrollo-web](https://github.com/EuniceUT/tecnm-desarrollo-web)
**Stack:** Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy, Alembic, SQLite, pytest y HTML/CSS/JavaScript vanilla.

> El dominio Tablero → Tarea se eligió del catálogo de la guía porque permite demostrar la relación 1:N, permisos por dueño, filtros y persistencia sin depender de servicios externos. La guía permite equipos de tres cuando el docente lo autoriza; confirmen ese punto antes de entregar.

## Alcance de los hitos

- **Hito 1:** contrato REST, dos entidades, validación y sobre uniforme de errores. Se conserva `RepositorioEnMemoria` como implementación del prototipo inicial.
- **Hito 2:** capas separadas, dependencia `get_repositorio`, registro, hash bcrypt, JWT, roles `user`/`admin` y autorización por propietario.
- **Hito 3:** persistencia SQLite, migración Alembic reversible, búsqueda parametrizada, CORS de lista blanca y creación de tareas transaccional con contador del tablero.

El proyecto queda en el estado acumulado del Hito 4: incluye la SPA de `frontend/`, el `Dockerfile` reproducible y el flujo E2E completo.

## Requisitos

- Python 3.12 o posterior (la guía requiere Python 3.10+).
- Git.
- Windows PowerShell, macOS o Linux.

No se necesita instalar un servidor de base de datos: SQLite viene con Python. El frontend (HTML, CSS y JavaScript vanilla) está en `frontend/` y lo sirve la misma aplicación FastAPI en la raíz `http://127.0.0.1:8000/`.

## Preparación en Windows PowerShell

Desde esta carpeta (`proyecto_integrador`):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edita `.env` y reemplaza `SECRET_KEY` por un valor aleatorio privado. Puedes generarlo con:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Pega el resultado en `SECRET_KEY`. `.env` y `proyecto.db` están excluidos de Git.

## Crear la base de datos y datos de demostración

En `.env`, define una clave solo para el administrador de demostración:

```dotenv
SEED_ADMIN_USERNAME=admin
SEED_ADMIN_PASSWORD=elige-una-clave-larga-y-unica
```

Ejecuta:

```powershell
alembic upgrade head
python -m scripts.seed
```

El seed es idempotente. Crea el usuario `admin` con la contraseña indicada y cinco tableros ficticios, cada uno con una tarea. No hay credenciales predeterminadas.

Para revertir el esquema por completo, después de respaldar cualquier información que quieras conservar:

```powershell
alembic downgrade base
```

## Ejecutar la API

```powershell
uvicorn src.main:app --reload --port 8000
```

- Swagger/OpenAPI: <http://127.0.0.1:8000/docs>
- Especificación JSON: <http://127.0.0.1:8000/openapi.json>
- Salud: <http://127.0.0.1:8000/health>

La base predeterminada es `sqlite:///./proyecto.db`, relativa a esta carpeta. Define `DATABASE_URL` en `.env` para usar otra ubicación o PostgreSQL.

## Pruebas

```powershell
pytest -q
```

La suite incluye **38 pruebas**: ocho del contrato inicial (Hito 1), diez de autenticación y autorización (Hito 2), trece de persistencia y OWASP (Hito 3) y siete del Hito 4 (SPA, Dockerfile y flujo E2E). Las pruebas crean una base SQLite temporal aplicando la migración Alembic.

## API

Todas las respuestas de error usan `{"error":{"codigo":"...","mensaje":"..."}}`; los errores 422 también incluyen `detalles`. Salvo registro, login y salud, se requiere `Authorization: Bearer <token>`.

| Método | Ruta | Función | Acceso |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/registro` | Registrar una cuenta `user` | Público |
| `POST` | `/api/token` | Validar credenciales y emitir JWT | Público |
| `GET` | `/api/tableros` | Listar los propios; admin ve todos | Autenticado |
| `POST` | `/api/tableros` | Crear un tablero | Autenticado |
| `GET` | `/api/tableros/buscar?texto=...` | Buscar por nombre | Autenticado |
| `GET` | `/api/tableros/{id}/tareas` | Listar tareas del tablero | Dueño o admin |
| `POST` | `/api/tableros/{id}/tareas` | Crear una tarea y actualizar contador | Dueño o admin |
| `GET` | `/api/tareas/{id}` | Consultar una tarea | Dueño o admin |
| `DELETE` | `/api/tareas/{id}` | Eliminar una tarea y bajar contador | Dueño o admin |
| `GET` | `/health` | Estado del servicio | Público |

### Ejemplo de uso

Registra una cuenta:

```powershell
$registro = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/registro `
  -ContentType 'application/json' `
  -Body '{"usuario":"amanda","password":"mi-clave-larga-segura"}'
```

Inicia sesión y crea un tablero:

```powershell
$login = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/token `
  -ContentType 'application/json' `
  -Body '{"usuario":"amanda","password":"mi-clave-larga-segura"}'
$headers = @{ Authorization = "Bearer $($login.access_token)" }
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/tableros `
  -Headers $headers -ContentType 'application/json' -Body '{"nombre":"Proyecto web"}'
```

Los usuarios se registran con rol `user`. El rol `admin` solo se asigna mediante la configuración del seed.

## Estructura

```text
src/
  core/          configuración, JWT, sesión y dependencias
  db/            sesión de SQLAlchemy
  models/        entidades SQLAlchemy
  repositories/  repositorios de usuarios, tableros y tareas
  routers/       rutas FastAPI
  schemas/       contratos Pydantic
  services/      reglas de negocio y permisos
frontend/         SPA con index.html, styles.css y app.js
migrations/      migraciones Alembic
scripts/seed.py  administrador y cinco ejemplos ficticios
tests/           38 pruebas organizadas por hito
docs/            propuesta, acuerdo, decisiones, checkpoints y evidencias
Dockerfile        imagen reproducible de la API y la SPA
```

## Decisiones y estado de entrega

- Dominio elegido: Tablero → Tarea.
- Diseño y trade-offs: [`docs/decisiones.md`](docs/decisiones.md).
- Propuesta: [`docs/00-propuesta.md`](docs/00-propuesta.md).
- Equipo: [`docs/equipo.md`](docs/equipo.md).
- Evidencia de ejecución: [`docs/evidencias/README.md`](docs/evidencias/README.md).

## Aportes por integrante

| Integrante | Aporte principal |
| :--- | :--- |
| Amanda Ideth Serrato Carmano | API, seguridad y contratos REST (hitos 1 y 2) |
| Orlando Tec Ciau | Persistencia, migraciones y pruebas (hito 3) |
| Eunice Esmeralda Uitzil Tuz | SPA del Hito 4, calidad, documentación y pruebas de integración |

El reparto completo por hito y la propuesta de roles están en [`docs/equipo.md`](docs/equipo.md).

## Hitos

| Hito | Resultado implementado | Tag |
| :--- | :--- | :--- |
| 1. Contrato y mock | API, validación, errores y pruebas | `v0.1-hito1` (snapshot Hito 1) |
| 2. Capas y seguridad | JWT, bcrypt, roles y permisos | `v0.2-hito2` (snapshot Hito 2) |
| 3. Persistencia y OWASP | SQLite, Alembic, transacción y controles | `v0.3-hito3` (snapshot Hito 3) |
| 4. Producto | SPA, Docker y flujo E2E | `v1.0-final` (entrega final) |

Los tags `v0.1-hito1`, `v0.2-hito2` y `v0.3-hito3` identifican snapshots acumulativos. Los commits históricos fueron reconstruidos para separar los estados; cada integrante debe conservar evidencia de su propia participación antes de la entrega formal.
