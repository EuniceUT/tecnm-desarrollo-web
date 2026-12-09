# Decisiones del proyecto

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero → Tarea
**Asistencia de IA:** se usó un asistente para implementar y revisar el borrador técnico de estos hitos. El equipo debe leer, ejecutar, comprender y corregir el material antes de firmar o presentarlo.

## Hito 1 · Contrato y mock

**Fecha de preparación:** 03/12/2026 · **Tag:** `v0.1-hito1` (asociado a su snapshot acumulativo reconstruido)

- **Qué se construyó:** el contrato acumulado conserva los DTOs Pydantic para tableros y tareas, rutas REST, validación de campos, OpenAPI y errores JSON uniformes. `RepositorioEnMemoria` conserva una implementación volátil de referencia; el servidor final usa SQLAlchemy.
- **Decisión:** representar el dominio Tablero → Tarea con nombres y estados explícitos; validar en el borde HTTP y mantener la relación 1:N.
- **Alternativa descartada:** usar biblioteca/libros; la guía prohíbe emplear el dominio de laboratorios.
- **Trade-off:** una implementación en memoria es sencilla y rápida, pero pierde datos al reiniciar y no gestiona múltiples procesos.
- **Qué siguió para el Hito 2:** separar router, servicio y repositorio; autenticar usuarios y aplicar permisos por propietario.
- **Asistencia de IA:** se generó un borrador de arquitectura, contrato y pruebas; el equipo debe verificar reglas y ejemplos antes de entregar.

## Hito 2 · Capas y seguridad

**Fecha de preparación:** 03/12/2026 · **Tag:** `v0.2-hito2` (asociado a su snapshot acumulativo reconstruido)

- **Qué se construyó:** routers HTTP, servicio de dominio, repositorio inyectable con `Depends`, registro, contraseñas bcrypt, JWT firmado con `sub`, `rol` y expiración, roles `user`/`admin` y respuestas 401/403 diferenciadas.
- **Decisión:** validar que el rol dentro del JWT aún coincide con el rol del usuario en la base; una cuenta inexistente o token alterado recibe 401.
- **Alternativa descartada:** guardar contraseñas de texto plano o asignar rol admin desde el endpoint público.
- **Trade-off:** el JWT de desarrollo usa una clave efímera si no se configura `.env`; tras un reinicio esos tokens dejan de servir. En despliegue se exige `SECRET_KEY` explícita.
- **Qué siguió para el Hito 3:** sustituir el almacenamiento de ejecución por SQLAlchemy y añadir migraciones, rollback, búsqueda parametrizada y CORS permitido explícitamente.
- **Asistencia de IA:** se pidió ayuda para proponer capas y casos de prueba; se corrigieron rutas y reglas según la guía local del curso.

## Hito 3 · Persistencia y OWASP

**Fecha de preparación:** 03/12/2026 · **Tag:** `v0.3-hito3` (asociado a su snapshot acumulativo reconstruido)

- **Qué se construyó:** modelos SQLAlchemy para usuario, tablero y tarea; SQLite de desarrollo; migración Alembic reversible; seed idempotente con administrador configurable y cinco ejemplos ficticios; contador actualizado en la misma transacción; búsqueda `ilike` con parámetros enlazados; CORS de lista blanca.
- **Decisión:** SQLite evita servicios adicionales en local. El contador del tablero hace visible una operación compuesta: si falla su actualización, el insert de tarea se revierte en la misma sesión.
- **Alternativa descartada:** `create_all` como instalación del esquema; se eligió una revisión versionada para que `upgrade` y `downgrade` sean repetibles.
- **Trade-off:** el seed necesita una contraseña de administrador definida por el operador en `.env`; no se distribuyen credenciales de demostración fijas.
- **Qué llegó en el Hito 4:** SPA de una página (login, listado, alta y borrado), Dockerfile reproducible, flujo E2E y demo de 5 minutos.
- **Asistencia de IA:** se solicitó implementación, documentación y revisión. El equipo debe inspeccionar, probar y apropiarse del código antes de declarar autoría final.

## Hito 4 · Producto

**Fecha de preparación:** 08/12/2026 · **Tag:** `v1.0-final`

- **Qué se construyó:** una SPA de una página en `frontend/` (`index.html`, `styles.css` y `app.js`, HTML/CSS/JS vanilla con `fetch`) que la API sirve en `GET /` y `/static/*`. Incluye login y registro con pestañas, lista de tableros con búsqueda (`/api/tableros/buscar`), formulario de creación de tablero, lista de tareas del tablero seleccionado, creación de tarea (estado, prioridad y fecha límite) y eliminación con `confirm()`. Los errores se muestran de forma visible: 401 (limpia el token y regresa al login), 403, 409, 422 (campo por campo) y 404/500. Se agregaron `Dockerfile`, `.dockerignore`, `pytest.ini` y siete pruebas nuevas (`tests/test_hito4.py`, 38 en verde) con el flujo E2E completo y la verificación estática del Dockerfile.
- **Decisión:** el token vive en `sessionStorage` y toda la comunicación pasa por una sola función `pedir()` que agrega el `Authorization`, serializa JSON y convierte los errores en mensajes legibles; así el manejo de 401/403/422 está en un solo lugar. La SPA se sirve desde la misma API (mismo origen), por lo que no necesita CORS adicional. El contenedor ejecuta `alembic upgrade head && uvicorn ... --host 0.0.0.0` para que la base exista en cada arranque.
- **Alternativa descartada:** montar `StaticFiles` en la raíz (`/`) como única ruta; se descartó porque intercepta las rutas desconocidas y compite con `/docs` y `/api`. Se prefirió una ruta explícita `GET /` más un montaje en `/static`.
- **Trade-off:** el `Dockerfile` no se construyó en la máquina de desarrollo porque no hay daemon de Docker; sus reglas (versión fija, dependencias antes del código, usuario sin privilegios, sin `.env`, `0.0.0.0:8000`) quedan verificadas por `test_04_dockerfile_cumple_las_reglas` y el build real se ejecuta en Codespaces o en la máquina del docente. En el contenedor la SQLite vive dentro de la imagen: sin volumen, un reinicio borra los datos de la demo.
- **Qué se aprendió al integrar el frontend:** el contrato se prueba de verdad al consumirlo; el 422 de Pydantic llega como lista de objetos (`loc`/`msg`) y no como texto; un `hidden` en HTML se pierde si una clase declara `display` (se corrigió con `[hidden] { display: none !important }`); y como las peticiones son asíncronas, cada actualización de lista debe esperar la respuesta antes de leer el DOM.
- **Problemas de despliegue resueltos:** la base de datos no se copia a la imagen (está prohibida por `.dockerignore`); en su lugar el arranque ejecuta la migración de Alembic. El `PORT` se lee en el `CMD` y `.env` queda fuera de la imagen y del repositorio; solo entra `.env.example`, sin valores reales.
- **Asistencia de IA:** se solicitó la estructura de la SPA, las reglas del Dockerfile y la redacción de las pruebas del Hito 4. El equipo debe inspeccionar, probar y apropiarse del código antes de declarar autoría final.

