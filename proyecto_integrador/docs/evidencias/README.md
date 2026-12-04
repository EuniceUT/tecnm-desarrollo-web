# Evidencias de verificacion

Fecha: 03/12/2026
Entorno: Windows, Python 3.12, SQLite temporal.

## Pruebas por snapshot

- `v0.1-hito1`: 8 pruebas aprobadas.
- `v0.2-hito2`: 18 pruebas acumuladas aprobadas (8 + 10).
- `v0.3-hito3`: 30 pruebas acumuladas aprobadas (8 + 10 + 12).

Comando usado en cada snapshot:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

## Persistencia y migraciones

En una base SQLite temporal se ejecutaron `alembic upgrade head`, `alembic check`, `alembic downgrade base` y `alembic upgrade head`. Alembic reporto que no habia diferencias nuevas.

El seed se ejecuto dos veces en una base temporal. El resultado fue 1 usuario administrador, 5 tableros y 5 tareas, sin duplicados.

`python -m pip check` termino con `No broken requirements found.`

## Tags y pendientes

Los tags `v0.1-hito1`, `v0.2-hito2` y `v0.3-hito3` apuntan a commits acumulativos separados en la rama `milestone-snapshots`. Los snapshots fueron reconstruidos por Codex; no acreditan los commits individuales de cada integrante. Siguen pendientes las firmas del equipo y la autorizacion docente para trabajar en grupo de tres.
