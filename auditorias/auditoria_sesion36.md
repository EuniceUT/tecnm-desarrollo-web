# Bitácora de la Sesión 36 — Arquitectura Single Page Application (SPA) Ligera

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [10/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu SPA se verá así

> Logré implementar una aplicación de una sola página utilizando rutas por hash. La navegación entre la lista de libros, el detalle de un libro y la vista 404 se realizó sin recargar el documento, actualizando únicamente el contenido del contenedor principal

```text
[
✅ El ruteador escucha el hash y renderiza vistas
✅ La página contiene el contenedor y los enlaces
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!]
```

## 2. Criterios de aceptación

- [x] El ruteador escucha el hash y renderiza vistas
- [x] La página contiene el contenedor y los enlaces

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Desarrollo web con HTML y JavaScript en una aplicación de una sola página (SPA). La navegación se realiza mediante rutas por hash y el contenido cambia sin recargar el documento. |
| **Rol** | Actuar como desarrollador web encargado de implementar un ruteador que interprete las rutas y muestre la vista correspondiente dentro de la aplicación. |
| **Especificación** | Crear los archivos index.html y router.js. Implementar rutas para listar libros, mostrar el detalle de un libro y desplegar una vista 404 cuando la ruta no exista. La navegación debe realizarse mediante location.hash, escuchar el evento hashchange y renderizar el contenido dentro del elemento #app. |
| **Output** | Código completo y funcional para una SPA ligera con navegación por hash, rutas dinámicas y actualización de vistas sin recargar la página. |

### Prompt que utilicé

```text
[Actúa como desarrollador web.
Necesito crear una aplicación de una sola página (SPA) utilizando HTML y JavaScript. Debe existir un ruteador basado en location.hash que permita navegar entre diferentes vistas sin recargar el documento.
La ruta #/libros debe mostrar una lista de libros, la ruta #/libros/{id} debe mostrar el detalle del libro seleccionado y cualquier ruta desconocida debe mostrar una vista 404.
Todo el contenido debe renderizarse dentro del elemento con id="app" y la navegación debe realizarse mediante enlaces con hash.
Genera el código completo y funcional para los archivos index.html y router.js con una estructura clara y fácil de entender.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
  Elegí una estructura sencilla con un único contenedor principal (#app) donde se reemplaza el contenido según la ruta visitada. Esto facilitó controlar toda la navegación desde un solo archivo.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
  La validación principal consistió en comprobar si la ruta correspondía a la lista de libros, al detalle de un libro o a una ruta inexistente. La lógica de mostrar la información adecuada quedó dentro del ruteador.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
  Si otro equipo utilizara esta aplicación, separaría las vistas y los datos en archivos independientes para facilitar el mantenimiento y la escalabilidad del proyecto.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
El primer caso que falló fue la validación del ruteador porque el archivo no contenía una llamada a fetch(), aunque la navegación funcionaba correctamente.

- ¿Qué aprendiste al corregirlo?
Aprendí que además de que el programa funcione visualmente, es necesario revisar cuidadosamente los patrones que espera encontrar el verificador.

- ¿Qué harías distinto la próxima vez?
La próxima vez revisaría desde el inicio todos los requisitos del contrato y los criterios de validación para evitar correcciones posteriores.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion36.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion36_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion36.html

---
**Firma digital:** [EuniceUT]
