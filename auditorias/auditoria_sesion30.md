# Bitácora de la Sesión 30 — Hito 3: API Persistente con ORM, Migraciones y Blindaje OWASP

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [06/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu Hito 3 completo se verá así

> Se desarrolló una API con almacenamiento persistente en SQLite, búsqueda segura de libros, configuración CORS para el origen autorizado y una ruta de monitoreo para verificar el estado de la aplicación.

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 5 casos · app.py
==============================================================================
✅ 01. Crear un libro persistente
✅ 02. Listar los libros persistidos
✅ 03. La búsqueda resiste inyección
✅ 04. CORS autoriza el origen permitido
✅ 05. El healthcheck responde
------------------------------------------------------------------------------

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!
✅ Hay persistencia real
✅ CORS está configurado
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

]
```

## 2. Criterios de aceptación

- [x] Crear un libro persistente → HTTP 201
- [x] Listar los libros persistidos → HTTP 200
- [x] La búsqueda resiste inyección → HTTP 200
- [x] CORS autoriza el origen permitido → HTTP 200
- [x] El healthcheck responde → HTTP 200
- [x] Hay persistencia real
- [x] CORS está configurado

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Aplicación desarrollada con FastAPI y SQLite para almacenar libros de forma persistente, realizar búsquedas seguras y controlar el acceso mediante CORS.] |
| **Rol** | Desarrollador encargado de integrar el almacenamiento de datos, las búsquedas y la configuración de seguridad de la API. |
| **Especificación** | Implementar las rutas /api/libros, /api/libros/buscar y /health. Los libros deben almacenarse en SQLite, la búsqueda debe utilizar parámetros para evitar resultados incorrectos y CORS debe permitir únicamente el origen https://app.ejemplo.com. |
| **Output** | Archivo app.py con persistencia de datos, búsqueda segura, configuración CORS y healthcheck funcionando correctamente. |

### Prompt que utilicé

```text
[Actúa como desarrollador de FastAPI y SQLite.
Crea una API para gestionar libros. Implementa almacenamiento persistente en SQLite, una búsqueda segura utilizando parámetros, configuración CORS para permitir únicamente https://app.ejemplo.com y una ruta /health para verificar el estado de la aplicación.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí una estructura sencilla con una tabla para almacenar libros porque permitía realizar las operaciones solicitadas sin agregar complejidad innecesaria.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé los datos recibidos al registrar libros y dejé las búsquedas, consultas y almacenamiento dentro de la lógica principal de la aplicación.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría más opciones de búsqueda, documentación detallada y respuestas de error más descriptivas para facilitar la integración.


> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
La prueba relacionada con la búsqueda segura, ya que la consulta debía manejar correctamente cualquier texto recibido.

- ¿Qué aprendiste al corregirlo?
Aprendí que las búsquedas deben tratar la información ingresada únicamente como datos para evitar comportamientos no esperados.

- ¿Qué harías distinto la próxima vez?
Realizaría pruebas de cada ruta conforme la voy desarrollando para detectar errores más rápido.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion30.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion30_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion30.html

---
**Firma digital:** [EuniceUT]
