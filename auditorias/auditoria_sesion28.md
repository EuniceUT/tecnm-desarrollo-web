# Bitácora de la Sesión 28 — Blindaje Web: Cross-Origin Resource Sharing (CORS)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu CORS se verá así

> Se configuró correctamente el acceso a la API mediante CORS, permitiendo únicamente el origen autorizado. También se verificó que las solicitudes de comprobación funcionaran correctamente y que los sitios no autorizados no recibieran permisos de acceso.
```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. El origen autorizado recibe permiso
✅ 02. El preflight autoriza el método
✅ 03. Un origen desconocido no recibe permiso
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ Se usa el middleware CORS
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El origen autorizado recibe permiso → HTTP 200
- [x] El preflight autoriza el método → HTTP 200
- [x] Un origen desconocido no recibe permiso → HTTP 200
- [x] Se usa el middleware CORS

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Aplicación desarrollada con FastAPI para controlar qué sitios web pueden acceder a la API mediante CORS. |
| **Rol** | Desarrollador encargado de configurar los permisos de acceso para los diferentes orígenes que consumen la API. |
| **Especificación** | Implementar la ruta /api/libros y configurar CORS para permitir únicamente el origen https://app.ejemplo.com, los métodos GET, POST y OPTIONS, así como los encabezados Content-Type y Authorization. |
| **Output** | Archivo app.py con la configuración CORS, la lista de orígenes permitidos y la ruta de prueba funcionando correctamente. |

### Prompt que utilicé

```text
[Actúa como desarrollador de FastAPI.
Configura CORS para una API. Permite únicamente el origen https://app.ejemplo.com, habilita los métodos GET, POST y OPTIONS, autoriza los encabezados Content-Type y Authorization e implementa una ruta /api/libros para verificar el funcionamiento.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí una configuración sencilla con una sola ruta de prueba porque era suficiente para comprobar que los permisos de acceso funcionaban correctamente.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé que solamente el origen autorizado recibiera permisos de acceso. La respuesta de la API se mantuvo simple porque el objetivo principal era controlar el acceso.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría más orígenes permitidos cuando fueran necesarios y documentaría claramente qué dominios tienen acceso.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
La validación relacionada con los encabezados CORS para el origen autorizado.

- ¿Qué aprendiste al corregirlo?
Aprendí que no basta con que la API responda correctamente; también es necesario configurar los permisos para que el navegador permita el acceso.

- ¿Qué harías distinto la próxima vez?
Definiría desde el inicio la lista de orígenes autorizados para evitar ajustes posteriores.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion28.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion28_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion28.html

---
**Firma digital:** [Usuario de GitHub]
