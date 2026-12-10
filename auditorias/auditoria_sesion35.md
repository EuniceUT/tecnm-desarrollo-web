# Bitácora de la Sesión 35 — Renderizado Dinámico del DOM y Estado del Cliente

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [10/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu interfaz reactiva se verá así

> Logré crear una lista de libros que se genera a partir de un estado en JavaScript. Cuando se presiona el botón Eliminar, el libro desaparece de la lista sin necesidad de recargar la página.


```text
[
✅ Hay estado, render y eventos
✅ La página carga el renderizador
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] Hay estado, render y eventos
- [x] La página carga el renderizador

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Desarrollo web con HTML y JavaScript en Google Colab. Se debe crear una lista de libros que pueda actualizarse sin recargar la página. |
| **Rol** | Actuar como desarrollador web encargado de manejar el estado de la aplicación y actualizar la interfaz cuando existan cambios. |
| **Especificación** | Crear un archivo index.html con una lista vacía y un archivo app.js que contenga un estado con libros, una función render() para mostrar la lista y botones para eliminar elementos. Al eliminar un libro debe actualizarse el estado y volver a renderizarse la lista sin recargar la página. |
| **Output** | Código funcional para index.html y app.js que cumpla con los criterios de verificación del laboratorio. |

### Prompt que utilicé

```text
[Actúa como desarrollador web.

Necesito crear una lista de libros en HTML y JavaScript utilizando un estado del cliente. Debe existir un objeto de estado, una función render() para mostrar la lista y botones que permitan eliminar libros.
Al eliminar un elemento, el estado debe actualizarse y la interfaz debe volver a renderizarse automáticamente sin recargar la página.
Genera el código completo y funcional para los archivos index.html y app.js, con una estructura clara y fácil de entender.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí guardar los libros como objetos con un identificador y un título porque facilita encontrar exactamente qué elemento debe eliminarse.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En esta actividad no hubo validaciones complejas, ya que todo se manejó desde el estado local de la aplicación. La lógica principal consistió en actualizar la lista y volver a renderizarla.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si otro equipo utilizara esta misma solución, agregaría funciones más separadas y comentarios para que el código fuera más fácil de mantener y entender.


> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Al principio me costó relacionar el estado con el renderizado de la interfaz.

- ¿Qué aprendiste al corregirlo?
Aprendí que no basta con eliminar un elemento visualmente; también es necesario actualizar el estado para que el cambio permanezca cuando se vuelva a generar la lista

- ¿Qué harías distinto la próxima vez?
La próxima vez planearía primero la estructura del estado antes de empezar a modificar el DOM.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion35.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion35_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion35.html

---
**Firma digital:** [EuniceUT]
