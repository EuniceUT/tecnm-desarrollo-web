# Acuerdo de equipo (borrador para revisión y firma)

**Proyecto:** Pantera: Tableros y Tareas

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)

**Dominio:** Tablero → Tarea

**Repositorio:** <https://github.com/EuniceUT/tecnm-desarrollo-web>
**Fecha de preparación:** 03/12/2026

> La guía del curso indica que los equipos son de dos; permite tres integrantes si el docente lo autoriza. El equipo confirma esa autorización antes de firmar y entregar este documento.

## 1. Integrantes y propuesta de roles

| Integrante | Rol principal propuesto | Rol secundario propuesto |
| :--- | :--- | :--- |
| Amanda Ideth Serrato Carmano | API y seguridad | Documentación y revisión |
| Orlando Tec Ciau | Persistencia y migraciones | Pruebas e integración |
| Eunice Esmeralda Uitzil Tuz | Interfaz futura y calidad | API y documentación |

Los roles son una propuesta de reparto; cada integrante debe poder explicar el proyecto completo y acordar la asignación antes de firmar.

## 2. Comunicación

- **Canal principal:** Teams / WhatsApp del equipo.
- **Frecuencia y tiempos de respuesta:** menos de 24 horas en días hábiles, y al menos una reunión antes de cada checkpoint.
- **Registro de acuerdos:** issues/commits del repositorio y `docs/decisiones.md`.

## 3. Trabajo en Git

- Rama principal: `main`.
- Ramas de trabajo sugeridas: `feat/[tema]` y `fix/[tema]`.
- Revisar cada cambio y confirmar que las pruebas pasan antes de integrarlo.
- Tags publicados: `v0.1-hito1`, `v0.2-hito2` y `v0.3-hito3` (identifican snapshots acumulativos separados, reconstruidos por Codex). Tag futuro: `v1.0-final`.
- No subir `.env`, claves, bases SQLite locales ni datos personales.

## 4. Definición de terminado

Un cambio se considera listo cuando está ejecutable, las pruebas correspondientes pasan, README y OpenAPI coinciden con la API y el equipo revisó el cambio. Cada integrante debe conservar evidencia de su propia participación y commits por hito.

## 5. Reparto por hito

| Hito | Responsable principal propuesto | Revisión/apoyo |
| :--- | :--- | :--- |
| 1. Contrato y mock | Amanda | Orlando y Eunice |
| 2. Autenticación y capas | Amanda y Eunice | Orlando |
| 3. Persistencia y OWASP | Orlando | Amanda y Eunice |
| 4. SPA y demo | Eunice | Equipo completo |

## 6. Aceptación

- [ ] El docente autorizó la participación de tres integrantes.
- [ ] Los integrantes revisaron el reparto y los acuerdos de comunicación.
- [ ] Los integrantes leyeron la guía y aceptan el alcance y la política de autoría.
- [ ] Los integrantes acuerdan mantener evidencia individual de sus aportes.

**Firmas:**

- Amanda Ideth Serrato Carmano: ____________________
- Orlando Tec Ciau: ____________________
- Eunice Esmeralda Uitzil Tuz: ____________________

