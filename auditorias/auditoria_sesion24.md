# Bitácora de la Sesión 24 — Migraciones de Base de Datos con Alembic / Phinx

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu migración se verá así

> La verificación confirmó que los archivos fueron creados correctamente y que la configuración de Alembic reconoció el modelo y los metadatos necesarios para realizar la migración.

```text
[
✅ El modelo Libro existe
✅ Alembic está configurado
✅ Env.py conoce los metadatos
------------------------------------------------------------------------------
RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

✅ La migración crea y revierte la tabla libros
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El modelo Libro existe
- [x] Alembic está configurado
- [x] Env.py conoce los metadatos
- [x] La migración crea y revierte la tabla libros

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Proyecto en Python utilizando SQLAlchemy, SQLite y Alembic. La migración debe crear y eliminar la tabla libros sin borrar la base completa. |
| **Rol** | Actuar como desarrollador encargado de configurar el modelo y las migraciones de la base de datos. |
| **Especificación** | Crear el modelo Libro con los campos id, titulo y anio. Configurar Alembic para usar biblioteca.db. La migración 0001 debe crear la tabla con upgrade() y eliminarla con downgrade(). |
| **Output** | Archivos modelos.py, alembic.ini, migrations/env.py y migrations/versions/0001_crear_libros.py funcionando correctamente y pasando la verificación. |

### Prompt que utilicé

```text
[Actúa como un desarrollador especializado en Python, SQLAlchemy y Alembic.

Necesito crear una migración inicial para una base de datos SQLite. Genera el código necesario para definir un modelo llamado Libro con los campos id, titulo y anio.

Además, configura correctamente Alembic para que utilice los metadatos del modelo y crea una migración versionada que incluya las funciones upgrade() y downgrade(), donde upgrade cree la tabla libros y downgrade la elimine.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí una estructura sencilla con un único modelo llamado Libro porque era suficiente para representar la información solicitada y facilitar la creación de la migración.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En esta práctica me enfoqué en que los datos requeridos existieran en el modelo y en que la tabla pudiera crearse y eliminarse correctamente mediante la migración.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría más modelos relacionados y una documentación más detallada para facilitar el uso y mantenimiento del proyecto.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
La configuración de la migración porque algunos elementos obligatorios no estaban definidos correctamente.

- ¿Qué aprendiste al corregirlo?
Aprendí que Alembic necesita estar conectado a los metadatos del modelo para poder detectar y aplicar los cambios del esquema.

- ¿Qué harías distinto la próxima vez?
Revisaría desde el inicio que todos los archivos de configuración estén completos antes de ejecutar la verificación.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion24.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion24_laboratorio%20(1).ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion24.html

---
**Firma digital:** [EuniceUT]
