# Bitácora de la Sesión 23 — Operaciones CRUD Transaccionales y Async Sessions

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu CRUD asíncrono se verá así

> 
Logré implementar un CRUD completo utilizando FastAPI, SQLAlchemy Async y aiosqlite. El sistema permite crear, consultar, actualizar y eliminar libros, cumpliendo con los códigos HTTP solicitados.


```text
[==============================================================================
VERIFICACIÓN DEL RESULTADO · 5 casos · app.py
==============================================================================
✅ 01. Crear un libro
✅ 02. Listar los libros
✅ 03. Actualizar el libro
✅ 04. Eliminar el libro
✅ 05. El libro eliminado ya no existe
------------------------------------------------------------------------------
RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

✅ La persistencia es asíncrona
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!]
```

## 2. Criterios de aceptación

- [x] Crear un libro → HTTP 201
- [x] Listar los libros → HTTP 200
- [x] Actualizar el libro → HTTP 200
- [x] Eliminar el libro → HTTP 204
- [x] El libro eliminado ya no existe → HTTP 404
- [x] La persistencia es asíncrona

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Aplicación web desarrollada con FastAPI en Python. Se utiliza SQLite como base de datos y SQLAlchemy con soporte asíncrono mediante aiosqlite. El objetivo es crear un CRUD completo para administrar libros. |
| **Rol** | Actuar como desarrollador backend encargado de implementar y probar una API REST con operaciones CRUD asíncronas. |
| **Especificación** | Crear endpoints para agregar, consultar, actualizar y eliminar libros. El POST debe devolver 201, los GET y PUT deben devolver 200, DELETE debe devolver 204 y las búsquedas de registros inexistentes deben devolver 404. La persistencia debe realizarse de forma asíncrona. |
| **Output** | Archivo app.py funcional que cumpla con todas las pruebas automáticas del laboratorio y responda en formato JSON. |

### Prompt que utilicé

```text
[Ayúdame a implementar un CRUD completo con FastAPI usando SQLAlchemy Async y aiosqlite. Debe cumplir los siguientes requisitos: crear, listar, consultar por id, actualizar y eliminar libros. Debe responder con los códigos HTTP 201, 200, 204 y 404 según corresponda, utilizar AsyncSession, create_async_engine y await en todos los accesos a la base de datos.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué? 
- Elegí una estructura sencilla con un modelo para la tabla de libros y un esquema Pydantic para validar los datos recibidos por la API. Esto hizo que el código fuera más organizado y fácil de mantener.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio? 
- Validé en la API que los registros existieran antes de actualizarlos o eliminarlos. La lógica de negocio se limitó al manejo de las operaciones CRUD.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API? 
- Si otro equipo consumiera esta API, agregaría documentación más detallada, validaciones adicionales y mensajes de error más descriptivos para facilitar la integración.


> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero? El primer error que apareció durante la verificación fue un HTTP 500 en todos los endpoints. Descubrí que la tabla libros no se estaba creando correctamente cuando el verificador ejecutaba las pruebas. También encontré problemas con la inicialización de la base de datos y con la forma en que el entorno cargaba la aplicación.
- ¿Qué aprendiste al corregirlo? Aprendí que una aplicación puede funcionar durante pruebas manuales y aun así fallar en una verificación automatizada debido a diferencias en el proceso de ejecución.
- ¿Qué harías distinto la próxima vez? La próxima vez revisaré primero la creación de tablas, la inicialización de la base de datos y el comportamiento del entorno de pruebas antes de modificar otras partes del código.

> 

## 6. Evidencia

- **Commit:** [enlace al commit]
- **Cuaderno ejecutado:** [enlace al cuaderno en tu fork]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion23.html

---
**Firma digital:** [EuniceUT]
