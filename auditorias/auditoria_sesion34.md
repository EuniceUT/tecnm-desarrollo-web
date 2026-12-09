# Bitácora de la Sesión 34 — Integración Frontend: Fetch API y JavaScript Asíncrono

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [09/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu cliente se verá así en el navegador

> Se implementó un cliente web utilizando Fetch API y async/await para obtener la información desde la API sin recargar la página. Los datos recibidos se mostraron correctamente dentro del elemento #lista, se validó el estado de la respuesta mediante response.ok y se incluyó el encabezado Authorization para las peticiones autenticadas.

```text
[
✅ El cliente usa fetch, valida la respuesta y autentica
✅ La página carga el cliente
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El cliente usa fetch, valida la respuesta y autentica
- [x] La página carga el cliente

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Desarrollar un cliente web utilizando HTML y JavaScript para consumir una API. La aplicación debe obtener información mediante Fetch API y actualizar el contenido de la página sin necesidad de recargarla. |
| **Rol** | Actúa como desarrollador frontend con experiencia en JavaScript moderno y consumo de APIs mediante Fetch API y programación asíncrona con async/await. |
| **Especificación** | Realizar peticiones utilizando fetch y async/await, validar la propiedad response.ok antes de procesar la respuesta, enviar el token mediante el encabezado Authorization: Bearer, utilizar JSON.stringify() cuando se envíen datos al servidor y mostrar los resultados obtenidos dentro del elemento HTML con identificador lista. |
| **Output** | Se espera generar los archivos index.html y app.js, permitiendo cargar datos desde una API, manejar errores de comunicación y renderizar dinámicamente la información obtenida en la página. |

### Prompt que utilicé

```text
[
Actúa como un desarrollador frontend especializado en JavaScript moderno y consumo de APIs.
Crea los archivos index.html y app.js para una aplicación que consulta una API de libros.
La solución debe utilizar fetch y async/await para realizar las peticiones, validar response.ok antes de leer la respuesta, enviar el token mediante el encabezado Authorization con formato Bearer, utilizar JSON.stringify cuando se envíen datos al servidor y mostrar los resultados obtenidos dentro del elemento HTML con id="lista".
]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Decidí mantener separados el HTML y el JavaScript para mejorar la organización del proyecto. El archivo HTML contiene únicamente la estructura de la página, mientras que el archivo JavaScript se encarga de la lógica de comunicación con la API y del renderizado de los datos.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé que la respuesta del servidor fuera correcta mediante response.ok antes de procesar la información recibida. La obtención y visualización de los datos quedó en el cliente, mientras que las validaciones de negocio permanecen del lado del servidor.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría documentación de los endpoints, ejemplos de respuestas y mensajes de error más descriptivos para facilitar la integración y el mantenimiento por parte de otros equipos.


> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
El primer problema fue la validación de la respuesta antes de procesar el JSON. Inicialmente se intentaba leer directamente la información sin comprobar si la petición había sido exitosa.

- ¿Qué aprendiste al corregirlo?
Aprendí que fetch no genera automáticamente un error cuando el servidor responde con códigos como 404 o 500. Es necesario revisar explícitamente la propiedad response.ok para manejar esos casos correctamente.

- ¿Qué harías distinto la próxima vez?
Implementaría desde el inicio una estrategia de manejo de errores más completa, contemplando fallos de conexión, respuestas inválidas y mensajes amigables para el usuario.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion34.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion34_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion34.html

---
**Firma digital:** [EuniceUT]
