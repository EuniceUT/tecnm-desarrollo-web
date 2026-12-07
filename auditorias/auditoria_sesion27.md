# Bitácora de la Sesión 27 — Blindaje OWASP: Prevención Total de SQL Injection (SQLi)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu búsqueda segura se verá así

> Se implementó una búsqueda de libros por título utilizando parámetros en las consultas. La búsqueda devolvió resultados correctos para consultas normales y evitó que entradas maliciosas mostraran información adicional. También se mantuvo el acceso directo a los libros mediante su identificador.

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. Una búsqueda normal encuentra un libro
✅ 02. El payload de inyección no devuelve toda la tabla
✅ 03. El acceso por id sigue funcionando
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ La consulta usa parámetros
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] Una búsqueda normal encuentra un libro → HTTP 200
- [x] El payload de inyección no devuelve toda la tabla → HTTP 200
- [x] El acceso por id sigue funcionando → HTTP 200
- [x] La consulta usa parámetros

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Aplicación desarrollada con FastAPI y SQLite para realizar búsquedas seguras de libros almacenados en una base de datos. |
| **Rol** | Desarrollador encargado de crear las consultas de búsqueda y consulta individual de libros. |
| **Especificación** | Implementar las rutas /api/libros/buscar y /api/libros/{id}. La búsqueda debe encontrar coincidencias por título utilizando parámetros y evitar que entradas maliciosas alteren el resultado de la consulta. |
| **Output** | Archivo app.py con la base de datos, los libros de prueba y las rutas de búsqueda y consulta funcionando correctamente |

### Prompt que utilicé

```text
[Actúa como desarrollador de FastAPI y SQLite.

Crea una aplicación para consultar libros. Implementa una ruta para buscar libros por título y otra para consultar un libro por id. La búsqueda debe utilizar parámetros para que el texto ingresado solo sea tratado como dato y no modifique la consulta.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí trabajar con una tabla sencilla de libros porque era suficiente para realizar las búsquedas y consultas solicitadas.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé que el libro solicitado existiera antes de devolver la información. La búsqueda y el filtrado quedaron dentro de la consulta correspondiente.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría más filtros de búsqueda y una documentación más detallada para facilitar su uso.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
La búsqueda con texto especial, ya que inicialmente no se estaba tratando correctamente como un dato de entrada.

- ¿Qué aprendiste al corregirlo?
Aprendí que es importante separar los datos que envía el usuario de la estructura de la consulta para evitar resultados inesperados.

- ¿Qué harías distinto la próxima vez?
Definiría desde el inicio las consultas utilizando parámetros para evitar ajustes posteriores.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion27.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion27_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion27.html

---
**Firma digital:** [Usuario de GitHub]
