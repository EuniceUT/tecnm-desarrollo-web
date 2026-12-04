# Checkpoint 3 - Hito 3

Equipo: Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz
Dominio: Tablero -> Tarea
Tag: `v0.3-hito3`

## Hecho

- SQLite con SQLAlchemy y migracion Alembic reversible.
- Seed idempotente con un administrador configurable y cinco tableros/tareas ficticios.
- Creacion de tarea y actualizacion de contador en una transaccion.
- Busqueda parametrizada, validacion y CORS configurable con lista blanca.
- Las 30 pruebas acumuladas pasan: ocho de Hito 1, diez de Hito 2 y doce de Hito 3.
- `alembic check` no reporta diferencias; upgrade, downgrade y upgrade funcionan.
- Dos ejecuciones del seed dejan 1 usuario, 5 tableros y 5 tareas; `pip check` no reporta dependencias rotas.

## Fuera de este alcance

La SPA, Dockerfile y flujo E2E corresponden al Hito 4.

## Pendiente externo

La guia pide autorizacion docente para un equipo de tres y firmas del acuerdo. Deben completarlas los integrantes y el docente.
