# Bitácora de la Sesión 37 — Pruebas Automatizadas E2E con Postman / Newman CLI

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [10/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu suite E2E se verá así

> Logré crear una colección de Postman con las peticiones necesarias para recorrer el flujo completo de la aplicación. La colección incluye registro, inicio de sesión, creación de libros, consulta de libros y consulta de perfil. También se configuró el entorno con la URL base y el almacenamiento del token para utilizarlo en las peticiones protegidas.

```text
[
✅ La colección tiene aserciones y variables
✅ El entorno define la URL base
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

✅ La colección tiene al menos cinco peticiones
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] La colección tiene aserciones y variables
- [x] El entorno define la URL base
- [x] La colección tiene al menos cinco peticiones

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Desarrollo de aplicaciones web utilizando APIs REST, Postman y Newman para ejecutar pruebas automatizadas de extremo a extremo. La colección debe validar el flujo completo de la aplicación mediante variables de entorno y aserciones. |
| **Rol** | Actuar como desarrollador encargado de diseñar y automatizar pruebas E2E que verifiquen el correcto funcionamiento de los servicios de la API. |
| **Especificación** | Crear los archivos coleccion.json y entorno.json. La colección debe contener las peticiones de registro, inicio de sesión, creación de libro, consulta de libros y perfil. El login debe guardar el token en una variable de entorno y las peticiones protegidas deben utilizar {{token}}. Cada petición debe incluir validaciones del código de respuesta y del contenido JSON recibido. |
| **Output** | Colección Postman v2.1 y archivo de entorno configurados para ejecutarse mediante Newman y validar el flujo completo de la aplicación. |

### Prompt que utilicé

```text
[
Actúa como desarrollador de pruebas para APIs REST.
Necesito crear una colección Postman v2.1 y un archivo de entorno para ejecutar pruebas automatizadas de extremo a extremo con Newman.
La colección debe incluir al menos cinco peticiones en este orden: registro, login, creación de libro, listado de libros y perfil. El inicio de sesión debe guardar el token utilizando pm.environment.set y las peticiones protegidas deben utilizar la variable {{token}}.
Cada petición debe validar el código HTTP recibido y al menos un campo del contenido JSON de la respuesta.
Genera los archivos coleccion.json y entorno.json con una estructura clara y compatible con Newman.
]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
  Elegí organizar la colección siguiendo el orden natural del flujo de uso de la aplicación: registro, autenticación y acceso a recursos protegidos. Esto permitió que cada petición dependiera correctamente de la información obtenida en la anterior.
  
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
  Validé en las pruebas los códigos de respuesta HTTP y la presencia de datos en el JSON recibido. La lógica interna de procesamiento quedó del lado de la aplicación y no de las pruebas.
  
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
  Si otro equipo utilizara esta API, agregaría más casos de prueba para escenarios de error como credenciales inválidas, token expirado o recursos inexistentes


> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
  El primer problema fue asegurar que la colección incluyera correctamente las variables y aserciones que esperaba el verificador.
  
- ¿Qué aprendiste al corregirlo?
  Aprendí que una prueba automatizada no solo debe comprobar que una petición responde, sino también validar que la respuesta contiene la información esperada

- ¿Qué harías distinto la próxima vez?
  La próxima vez revisaría desde el principio que todos los requisitos del contrato estén presentes antes de ejecutar la verificación final.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion37.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion37_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion37.html

---
**Firma digital:** [EuniceUT]
