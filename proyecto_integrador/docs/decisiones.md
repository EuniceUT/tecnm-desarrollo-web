# Decisiones del proyecto

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero â†’ Tarea
**Asistencia de IA:** se usÃ³ un asistente para implementar y revisar el borrador tÃ©cnico de estos hitos. El equipo debe leer, ejecutar, comprender y corregir el material antes de firmar o presentarlo.

## Hito 1 Â· Contrato y mock

**Fecha de preparaciÃ³n:** 03/12/2026 Â· **Tag:** `v0.1-hito1` (asociado a su snapshot acumulativo reconstruido)

- **QuÃ© se construyÃ³:** el contrato acumulado conserva los DTOs Pydantic para tableros y tareas, rutas REST, validaciÃ³n de campos, OpenAPI y errores JSON uniformes. `RepositorioEnMemoria` conserva una implementaciÃ³n volÃ¡til de referencia; el servidor final usa SQLAlchemy.
- **DecisiÃ³n:** representar el dominio Tablero â†’ Tarea con nombres y estados explÃ­citos; validar en el borde HTTP y mantener la relaciÃ³n 1:N.
- **Alternativa descartada:** usar biblioteca/libros; la guÃ­a prohÃ­be emplear el dominio de laboratorios.
- **Trade-off:** una implementaciÃ³n en memoria es sencilla y rÃ¡pida, pero pierde datos al reiniciar y no gestiona mÃºltiples procesos.
- **QuÃ© siguiÃ³ para el Hito 2:** separar router, servicio y repositorio; autenticar usuarios y aplicar permisos por propietario.
- **Asistencia de IA:** se generÃ³ un borrador de arquitectura, contrato y pruebas; el equipo debe verificar reglas y ejemplos antes de entregar.

## Hito 2 Â· Capas y seguridad

**Fecha de preparaciÃ³n:** 03/12/2026 Â· **Tag:** `v0.2-hito2` (asociado a su snapshot acumulativo reconstruido)

- **QuÃ© se construyÃ³:** routers HTTP, servicio de dominio, repositorio inyectable con `Depends`, registro, contraseÃ±as bcrypt, JWT firmado con `sub`, `rol` y expiraciÃ³n, roles `user`/`admin` y respuestas 401/403 diferenciadas.
- **DecisiÃ³n:** validar que el rol dentro del JWT aÃºn coincide con el rol del usuario en la base; una cuenta inexistente o token alterado recibe 401.
- **Alternativa descartada:** guardar contraseÃ±as de texto plano o asignar rol admin desde el endpoint pÃºblico.
- **Trade-off:** el JWT de desarrollo usa una clave efÃ­mera si no se configura `.env`; tras un reinicio esos tokens dejan de servir. En despliegue se exige `SECRET_KEY` explÃ­cita.
- **QuÃ© siguiÃ³ para el Hito 3:** sustituir el almacenamiento de ejecuciÃ³n por SQLAlchemy y aÃ±adir migraciones, rollback, bÃºsqueda parametrizada y CORS permitido explÃ­citamente.
- **Asistencia de IA:** se pidiÃ³ ayuda para proponer capas y casos de prueba; se corrigieron rutas y reglas segÃºn la guÃ­a local del curso.

## Hito 3 Â· Persistencia y OWASP

**Fecha de preparaciÃ³n:** 03/12/2026 Â· **Tag:** `v0.3-hito3` (asociado a su snapshot acumulativo reconstruido)

- **QuÃ© se construyÃ³:** modelos SQLAlchemy para usuario, tablero y tarea; SQLite de desarrollo; migraciÃ³n Alembic reversible; seed idempotente con administrador configurable y cinco ejemplos ficticios; contador actualizado en la misma transacciÃ³n; bÃºsqueda `ilike` con parÃ¡metros enlazados; CORS de lista blanca.
- **DecisiÃ³n:** SQLite evita servicios adicionales en local. El contador del tablero hace visible una operaciÃ³n compuesta: si falla su actualizaciÃ³n, el insert de tarea se revierte en la misma sesiÃ³n.
- **Alternativa descartada:** `create_all` como instalaciÃ³n del esquema; se eligiÃ³ una revisiÃ³n versionada para que `upgrade` y `downgrade` sean repetibles.
- **Trade-off:** el seed necesita una contraseÃ±a de administrador definida por el operador en `.env`; no se distribuyen credenciales de demostraciÃ³n fijas.
- **QuÃ© falta para el Hito 4:** SPA de login/listado/alta/borrado, Dockerfile y flujo E2E; queda fuera de este encargo.
- **Asistencia de IA:** se solicitÃ³ implementaciÃ³n, documentaciÃ³n y revisiÃ³n. El equipo debe inspeccionar, probar y apropiarse del cÃ³digo antes de declarar autorÃ­a final.

## Hito 4 Â· Producto

Pendiente. No se implementÃ³ en este alcance.

