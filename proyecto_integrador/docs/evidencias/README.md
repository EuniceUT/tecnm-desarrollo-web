# Evidencias de verificacion

Fecha: 03/12/2026
Entorno: Windows, Python 3.12, SQLite temporal.

## Pruebas por snapshot

- `v0.1-hito1`: 8 pruebas aprobadas.
- `v0.2-hito2`: 18 pruebas acumuladas aprobadas (8 + 10).
- `v0.3-hito3`: 31 pruebas acumuladas aprobadas (8 + 10 + 13).
- `v1.0-final`: 38 pruebas acumuladas aprobadas (8 + 10 + 13 + 7), incluido el
  flujo E2E del Hito 4 (`tests/test_hito4.py::test_06_flujo_e2e_completo`).

Comando usado en cada snapshot:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

Evidencias del Hito 4:

- `pytest-hito4.txt` — salida completa de `pytest -v` con las 38 pruebas.
- `demo-viva-hito4.txt` — 20/21 verificaciones en vivo contra la SPA
  (`GET /`, estáticos, registro, login, crear tablero/tarea, buscar, eliminar,
  y los errores 401/403/409/422). La única pendiente es `docker build`,
  porque este entorno no tiene daemon de Docker; las reglas del Dockerfile
  quedan verificadas por `tests/test_hito4.py::test_04_dockerfile_cumple_las_reglas`.

## Persistencia y migraciones

En una base SQLite temporal se ejecutaron `alembic upgrade head`, `alembic check`, `alembic downgrade base` y `alembic upgrade head`. Alembic reporto que no habia diferencias nuevas.

El seed se ejecuto dos veces en una base temporal. El resultado fue 1 usuario administrador, 5 tableros y 5 tareas, sin duplicados.

`python -m pip check` termino con `No broken requirements found.`

## Tags y pendientes

Los tags `v0.1-hito1`, `v0.2-hito2` y `v0.3-hito3` apuntan a commits acumulativos separados en la rama `milestone-snapshots`. Los snapshots fueron reconstruidos por Codex; no acreditan los commits individuales de cada integrante. Siguen pendientes las firmas del equipo y la autorizacion docente para trabajar en grupo de tres.

El tag `v1.0-final` apunta al commit del Hito 4 en `main` (SPA, Dockerfile, flujo E2E y 38 pruebas). El 08/12/2026 se unifico el trabajo local de los cuatro hitos dentro de `proyecto_integrador/`, la carpeta que usa el enlace del repositorio; la version anterior que estaba en GitHub (`proyecto_integrador/` con arquitectura distinta) quedo reemplazada por esta acumulada, y el archivo de esta carpeta (`docs/evidencias/README.md`) se conservo y se actualizo.
