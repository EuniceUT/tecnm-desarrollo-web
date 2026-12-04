# Propuesta del Proyecto Integrador

**Proyecto:** Pantera: Tableros y Tareas

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio elegido:** Tablero → Tarea

**Repositorio:** <https://github.com/Amanda1Serrato/tecnm-desarrollo-web>
**Fecha de preparación:** 03/12/2026

## 1. Problema y usuario

El proyecto permite que una persona organice sus pendientes por proyecto y consulte su avance. Un tablero agrupa tareas; cada tarea tiene estado y prioridad. La API protege los datos por cuenta y ofrece a un administrador una vista general para soporte y demostración.

## 2. Entidades

### Tablero (entidad principal)

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | Sí | Generado por la base de datos |
| nombre | texto | Sí | Entre 1 y 100 caracteres, sin espacios en blanco extremos |
| usuario_id | entero | Sí | Dueño; llave foránea a usuarios |
| total_tareas | entero | Sí | No negativo; aumenta al crear tarea y disminuye al eliminar |

### Tarea (entidad secundaria)

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | Sí | Generado por la base de datos |
| tablero_id | entero | Sí | Llave foránea al tablero |
| titulo | texto | Sí | Entre 1 y 120 caracteres |
| estado | texto | Sí | `pendiente`, `en_progreso` o `hecha` |
| prioridad | texto | Sí | `baja`, `media` o `alta` |

### Usuario

| Campo | Tipo | Regla |
| :--- | :--- | :--- |
| id | entero | Generado por la base de datos |
| usuario | texto | Único, normalizado a minúsculas, de 3 a 30 caracteres |
| password_hash | texto | bcrypt; nunca se devuelve por HTTP |
| rol | texto | `user` o `admin` |

**Relación:** un tablero tiene muchas tareas (1:N). El dueño o un admin puede consultar el tablero y sus tareas.

## 3. Endpoints

| # | Método | Ruta | Qué hace | Auth | Hito |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | POST | `/api/registro` | Crea usuario `user` | No | 2 |
| 2 | POST | `/api/token` | Login y JWT | No | 2 |
| 3 | GET | `/api/tableros` | Lista los propios; admin ve todos | Sí | 1* |
| 4 | POST | `/api/tableros` | Crea tablero | Sí | 1* |
| 5 | GET | `/api/tableros/{id}/tareas` | Lista tareas | Sí | 1* |
| 6 | POST | `/api/tableros/{id}/tareas` | Crea tarea y actualiza contador | Sí | 1* |
| 7 | GET | `/api/tareas/{id}` | Consulta tarea | Sí | 1* |
| 8 | DELETE | `/api/tareas/{id}` | Elimina tarea | Sí | 1* |
| 9 | GET | `/health` | Estado del servicio | No | 1* |
| 10 | GET | `/api/tableros/buscar?texto=` | Busca por nombre, consulta parametrizada | Sí | 3 |

## 4. Reglas de negocio

1. Cada usuario ve únicamente sus tableros; admin puede ver todos.
2. Solo el dueño o admin puede leer o eliminar tareas de un tablero.
3. Una tarea siempre pertenece a un tablero existente.
4. El estado y prioridad solo aceptan los valores enumerados.
5. Crear o eliminar una tarea actualiza el contador del tablero en la misma transacción.
6. La búsqueda usa parámetros SQL y nunca concatena el texto como una instrucción.

## 5. Casos del contrato Hito 1

Los ocho casos HTTP están en `tests/test_hito1.py`: crear tablero válido e inválido, listar, crear tarea válida, rechazar un tablero inexistente, listar tareas, eliminar y verificar 404, y comprobar 405 para un método no permitido.

## 6. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación |
| :--- | :---: | :---: | :--- |
| Exposición de datos de otro usuario | Media | Alto | Filtrar por dueño en el servicio y probar acceso ajeno |
| Cambios parciales al crear una tarea | Media | Alto | Una sesión por solicitud, flush y rollback; prueba de fallo simulado |
| Secreto JWT subido al repositorio | Media | Alto | `.env` ignorado, `.env.example` sin secreto real y revisión antes de publicar |
| CORS demasiado abierto | Media | Medio | Orígenes explícitos configurados en `CORS_ORIGINS` |

## 7. Plan por hito

| Hito | Qué tendremos listo | Responsable sugerido |
| :--- | :--- | :--- |
| 1 | Contrato, validación, errores, documentación y 8 pruebas | Amanda y Orlando |
| 2 | Capas, JWT, roles, permisos y 10 pruebas | Amanda y Eunice |
| 3 | SQLite, migración, seed, transacción, OWASP y 12 pruebas | Orlando y Eunice |
| 4 | SPA, Docker y demostración (pendiente) | Equipo completo |

La distribución es una propuesta para acordar entre integrantes, no evidencia de tareas ya aceptadas.

## 8. Equipo y alcance

La guía recomienda equipos de dos; para tres integrantes solicita autorización del docente. Confirmen esa autorización antes de entregar. Se limita el producto a las dos entidades de negocio y la cuenta de usuario; no incluye pagos, chat, servicios externos, aplicaciones móviles ni framework frontend.
