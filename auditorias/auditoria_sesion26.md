# Bitácora de la Sesión 26 — Transacciones ACID, Aislamiento y Rollback

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu préstamo transaccional se verá así

> Se logró consultar el libro, registrar un préstamo cuando había ejemplares disponibles y evitar nuevos préstamos cuando ya no quedaban existencias. El stock se mantuvo correcto en todo momento.

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 5 casos · app.py
==============================================================================
✅ 01. El libro inicia con un ejemplar
✅ 02. El primer préstamo se completa
✅ 03. El stock quedó en cero
✅ 04. El segundo préstamo falla con 409
✅ 05. El stock no quedó negativo
------------------------------------------------------------------------------
RESULTADO: 5/5 casos correctos. ¡Resultado logrado!
✅ La operación usa una transacción
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El libro inicia con un ejemplar → HTTP 200
- [x] El primer préstamo se completa → HTTP 201
- [x] El stock quedó en cero → HTTP 200
- [x] El segundo préstamo falla con 409 → HTTP 409
- [x] El stock no quedó negativo → HTTP 200
- [x] La operación usa una transacción

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Aplicación desarrollada con FastAPI, SQLite y SQLAlchemy para administrar préstamos de libros. |
| **Rol** | Desarrollador encargado de implementar el registro de préstamos y el control de ejemplares disponibles. |
| **Especificación** | Crear las rutas /api/libros/{id} y /api/prestamos. El préstamo debe descontar un ejemplar y registrar el movimiento. Si no existen ejemplares disponibles, debe responder con error 409 sin modificar la información almacenada. |
| **Output** | Archivo app.py con los modelos, la base de datos, los datos iniciales y las rutas de consulta y préstamo funcionando correctamente. |

### Prompt que utilicé

```text
[Actúa como desarrollador de FastAPI y SQLAlchemy.
Necesito crear una aplicación para préstamos de libros. Implementa los modelos necesarios, la ruta para consultar un libro y la ruta para registrar préstamos. El préstamo debe descontar ejemplares disponibles y evitar cambios cuando ya no exista stock.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí utilizar una tabla para los libros y otra para los préstamos porque así es más fácil llevar el control de los ejemplares disponibles y de los registros realizados.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé que el libro existiera y que tuviera ejemplares disponibles antes de registrar el préstamo. El descuento de existencias y el registro del préstamo quedaron dentro de la operación principal.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría más información en las respuestas y una documentación más completa para que las rutas fueran más fáciles de utilizar.
> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
El caso donde se intentaba realizar un préstamo cuando ya no había ejemplares disponibles.

- ¿Qué aprendiste al corregirlo?
Aprendí que primero se debe comprobar la disponibilidad antes de guardar cambios para evitar información incorrecta.

- ¿Qué harías distinto la próxima vez?
Definiría desde el inicio todos los posibles escenarios de error para evitar correcciones posteriores.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion26.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion26_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion26.html

---
**Firma digital:** [EuniceUT]
