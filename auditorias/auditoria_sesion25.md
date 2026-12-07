# Bitácora de la Sesión 25 — Consultas Complejas, Joins y Carga Ansiosa (Eager Loading)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu consulta ansiosa se verá así

> La aplicación permitió consultar los autores junto con sus libros, obtener un autor específico con sus libros y mantener disponible el listado de libros. Además, la consulta utilizó carga ansiosa para recuperar la información relacionada.

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. Los autores llegan con sus libros
✅ 02. Un autor concreto trae sus libros
✅ 03. El listado de libros sigue disponible
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ Se usa carga ansiosa
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] Los autores llegan con sus libros → HTTP 200
- [x] Un autor concreto trae sus libros → HTTP 200
- [x] El listado de libros sigue disponible → HTTP 200
- [x] Se usa carga ansiosa

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Aplicación desarrollada con FastAPI, SQLAlchemy y SQLite para consultar autores y libros relacionados. |
| **Rol** | Desarrollador encargado de crear los modelos, las rutas y las consultas de autores con sus libros. |
| **Especificación** | Crear los modelos Autor y Libro, registrar los datos solicitados y desarrollar las rutas /api/autores, /api/autores/{id} y /api/libros. La consulta de autores debe incluir sus libros utilizando selectinload. |
| **Output** | Archivo app.py con los modelos, la base de datos, los datos de prueba y las rutas funcionando correctamente. |

### Prompt que utilicé

```text
[Actúa como desarrollador de FastAPI y SQLAlchemy.

Necesito crear una aplicación con los modelos Autor y Libro relacionados entre sí. Implementa las rutas para consultar todos los autores con sus libros, obtener un autor específico con sus libros y listar los libros registrados. Utiliza selectinload para cargar la información relacionada y registra los datos solicitados.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí trabajar con dos modelos, Autor y Libro, relacionados entre sí para organizar la información de forma sencilla y facilitar las consultas.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé que el autor solicitado exista antes de devolver la información. La obtención de los libros relacionados quedó en la lógica de las consultas.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría más filtros de búsqueda y una documentación más detallada de las rutas disponibles.


> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
La consulta de autores con sus libros porque inicialmente no se estaba cargando toda la información relacionada.

- ¿Qué aprendiste al corregirlo?
Aprendí que es importante recuperar los datos relacionados de forma conjunta para evitar consultas innecesarias.

- ¿Qué harías distinto la próxima vez?
Definiría desde el inicio las relaciones entre las tablas para simplificar el desarrollo de las consultas.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/new/main/auditorias/auditoria_sesion24.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion25_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion25.html

---
**Firma digital:** [EuniceUT]
