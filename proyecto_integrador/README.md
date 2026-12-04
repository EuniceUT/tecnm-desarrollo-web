# Pantera: Tableros y Tareas

API REST para que estudiantes organicen proyectos y dividan su trabajo en tareas. Cada tablero pertenece a una cuenta; solo su dueÃ±a o un administrador puede consultarlo. El sistema valida las entradas, protege las contraseÃ±as, conserva los cambios en SQLite y permite buscar tableros sin ejecutar como SQL el texto recibido.

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201) Â· TecnolÃ³gico Nacional de MÃ©xico, Campus CancÃºn

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero â†’ Tarea

**Repositorio:** [tecnm-desarrollo-web](https://github.com/Amanda1Serrato/tecnm-desarrollo-web)
**Stack:** Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy, Alembic, SQLite, pytest y HTML/CSS/JavaScript vanilla.

> El dominio Tablero â†’ Tarea se eligiÃ³ del catÃ¡logo de la guÃ­a porque permite demostrar la relaciÃ³n 1:N, permisos por dueÃ±o, filtros y persistencia sin depender de servicios externos. La guÃ­a permite equipos de tres cuando el docente lo autoriza; confirmen ese punto antes de entregar.

## Alcance de los hitos

- **Hito 1:** contrato REST, dos entidades, validaciÃ³n y sobre uniforme de errores. Se conserva `RepositorioEnMemoria` como implementaciÃ³n del prototipo inicial.
- **Hito 2:** capas separadas, dependencia `get_repositorio`, registro, hash bcrypt, JWT, roles `user`/`admin` y autorizaciÃ³n por propietario.
- **Hito 3:** persistencia SQLite, migraciÃ³n Alembic reversible, bÃºsqueda parametrizada, CORS de lista blanca y creaciÃ³n de tareas transaccional con contador del tablero.

El proyecto queda en el estado acumulado del Hito 3. La SPA, el Dockerfile y el flujo E2E corresponden al Hito 4.

## Requisitos

- Python 3.12 o posterior (la guÃ­a requiere Python 3.10+).
- Git.
- Windows PowerShell, macOS o Linux.

No se necesita instalar un servidor de base de datos: SQLite viene con Python. El frontend del Hito 4 todavÃ­a no forma parte de este alcance.

## PreparaciÃ³n en Windows PowerShell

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

Pega el resultado en `SECRET_KEY`. `.env` y `proyecto.db` estÃ¡n excluidos de Git.

## Crear la base de datos y datos de demostraciÃ³n

En `.env`, define una clave solo para el administrador de demostraciÃ³n:

```dotenv
SEED_ADMIN_USERNAME=admin
SEED_ADMIN_PASSWORD=elige-una-clave-larga-y-unica
```

Ejecuta:

```powershell
alembic upgrade head
python -m scripts.seed
```

El seed es idempotente. Crea el usuario `admin` con la contraseÃ±a indicada y cinco tableros ficticios, cada uno con una tarea. No hay credenciales predeterminadas.

Para revertir el esquema por completo, despuÃ©s de respaldar cualquier informaciÃ³n que quieras conservar:

```powershell
alembic downgrade base
```

## Ejecutar la API

```powershell
uvicorn src.main:app --reload --port 8000
```

- Swagger/OpenAPI: <http://127.0.0.1:8000/docs>
- EspecificaciÃ³n JSON: <http://127.0.0.1:8000/openapi.json>
- Salud: <http://127.0.0.1:8000/health>

La base predeterminada es `sqlite:///./proyecto.db`, relativa a esta carpeta. Define `DATABASE_URL` en `.env` para usar otra ubicaciÃ³n o PostgreSQL.

## Pruebas

```powershell
pytest -q
```

La suite incluye ocho casos del contrato inicial, diez de autenticaciÃ³n y autorizaciÃ³n, y doce de persistencia y OWASP. Las pruebas crean una base SQLite temporal aplicando la migraciÃ³n Alembic.

## API

Todas las respuestas de error usan `{"error":{"codigo":"...","mensaje":"..."}}`; los errores 422 tambiÃ©n incluyen `detalles`. Salvo registro, login y salud, se requiere `Authorization: Bearer <token>`.

| MÃ©todo | Ruta | FunciÃ³n | Acceso |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/registro` | Registrar una cuenta `user` | PÃºblico |
| `POST` | `/api/token` | Validar credenciales y emitir JWT | PÃºblico |
| `GET` | `/api/tableros` | Listar los propios; admin ve todos | Autenticado |
| `POST` | `/api/tableros` | Crear un tablero | Autenticado |
| `GET` | `/api/tableros/buscar?texto=...` | Buscar por nombre | Autenticado |
| `GET` | `/api/tableros/{id}/tareas` | Listar tareas del tablero | DueÃ±o o admin |
| `POST` | `/api/tableros/{id}/tareas` | Crear una tarea y actualizar contador | DueÃ±o o admin |
| `GET` | `/api/tareas/{id}` | Consultar una tarea | DueÃ±o o admin |
| `DELETE` | `/api/tareas/{id}` | Eliminar una tarea y bajar contador | DueÃ±o o admin |
| `GET` | `/health` | Estado del servicio | PÃºblico |

### Ejemplo de uso

Registra una cuenta:

```powershell
$registro = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/registro `
  -ContentType 'application/json' `
  -Body '{"usuario":"amanda","password":"mi-clave-larga-segura"}'
```

Inicia sesiÃ³n y crea un tablero:

```powershell
$login = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/token `
  -ContentType 'application/json' `
  -Body '{"usuario":"amanda","password":"mi-clave-larga-segura"}'
$headers = @{ Authorization = "Bearer $($login.access_token)" }
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/tableros `
  -Headers $headers -ContentType 'application/json' -Body '{"nombre":"Proyecto web"}'
```

Los usuarios se registran con rol `user`. El rol `admin` solo se asigna mediante la configuraciÃ³n del seed.

## Estructura

```text
src/
  core/          configuraciÃ³n, JWT, sesiÃ³n y dependencias
  models/        entidades SQLAlchemy
  repositories/  repositorio SQL y repositorio inicial en memoria
  routers/       rutas FastAPI
  schemas/       contratos Pydantic
  services/      reglas de negocio y permisos
migrations/      migraciones Alembic
scripts/seed.py  administrador y cinco ejemplos ficticios
tests/           30 pruebas organizadas por hito
docs/            propuesta, acuerdo, decisiones y checkpoints
```

## Decisiones y estado de entrega

- Dominio elegido: Tablero â†’ Tarea.
- DiseÃ±o y trade-offs: [`docs/decisiones.md`](docs/decisiones.md).
- Propuesta: [`docs/00-propuesta.md`](docs/00-propuesta.md).
- Equipo: [`docs/equipo.md`](docs/equipo.md).
- Evidencia de ejecuciÃ³n: [`docs/evidencias/README.md`](docs/evidencias/README.md).

## Hitos

| Hito | Resultado implementado | Tag |
| :--- | :--- | :--- |
| 1. Contrato y mock | API, validaciÃ³n, errores y pruebas | `v0.1-hito1` (snapshot Hito 1) |
| 2. Capas y seguridad | JWT, bcrypt, roles y permisos | `v0.2-hito2` (snapshot Hito 2) |
| 3. Persistencia y OWASP | SQLite, Alembic, transacciÃ³n y controles | `v0.3-hito3` (snapshot Hito 3) |
| 4. Producto | SPA, Docker y flujo E2E | Fuera de este alcance |




Los tres tags apuntan a commits acumulativos distintos en orden. Los commits históricos fueron reconstruidos por Codex para separar los estados; los integrantes deben realizar o validar sus propios commits requeridos y completar firmas/autorización docente antes de la entrega formal.

- Revision docente: rama [milestone-snapshots](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/tree/milestone-snapshots). Tags: [v0.1-hito1](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/tree/v0.1-hito1), [v0.2-hito2](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/tree/v0.2-hito2) y [v0.3-hito3](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/tree/v0.3-hito3); cada uno apunta a un commit distinto y acumulativo.
