# Bitácora de la Sesión 29 — Protección Anti-CSRF y Cookies HttpOnly / SameSite

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu protección CSRF se verá así

> Se implementó un inicio de sesión que genera una cookie protegida, se obtuvo un token CSRF para la sesión activa y se verificó que el cierre de sesión solo funcionara cuando se enviara el token correcto.

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 4 casos · app.py
==============================================================================
✅ 01. El login emite una cookie HttpOnly y SameSite
✅ 02. El logout sin token se rechaza
✅ 03. El token CSRF se obtiene
✅ 04. El logout con token funciona
------------------------------------------------------------------------------
RESULTADO: 4/4 casos correctos. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El login emite una cookie HttpOnly y SameSite → HTTP 200
- [x] El logout sin token se rechaza → HTTP 403
- [x] El token CSRF se obtiene → HTTP 200
- [x] El logout con token funciona → HTTP 204

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Aplicación desarrollada con FastAPI para manejar el inicio y cierre de sesión utilizando cookies y validación mediante token CSRF. |
| **Rol** | Desarrollador encargado de implementar la autenticación básica y la protección de acciones sensibles. |
| **Especificación** | Implementar las rutas /api/login, /api/csrf y /api/logout. El inicio de sesión debe generar una cookie HttpOnly con SameSite=Lax. El cierre de sesión debe requerir un token CSRF válido enviado en el encabezado X-CSRF-Token. |
| **Output** | Archivo app.py con la autenticación, la generación del token CSRF, la configuración de la cookie y la validación del cierre de sesión funcionando correctamente. |

### Prompt que utilicé

```text
[Actúa como desarrollador de FastAPI.
Crea una aplicación con inicio y cierre de sesión. El login debe generar una cookie HttpOnly con SameSite=Lax, debe existir una ruta para obtener un token CSRF y el logout debe permitir la acción únicamente cuando se envíe un token válido en el encabezado X-CSRF-Token.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí utilizar una cookie para identificar la sesión y un token independiente para validar acciones importantes, ya que permite un mejor control sobre las solicitudes realizadas.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé que existiera una sesión activa y que el token recibido coincidiera con el token generado para esa sesión. La administración de las sesiones quedó dentro de la lógica principal de la aplicación.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría una mejor gestión de usuarios y documentación más detallada sobre el uso de las cookies y los tokens. La solución quedó enfocada en permitir únicamente acciones autorizadas por el usuario. 
> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
La validación del cierre de sesión cuando no se enviaba el encabezado con el token CSRF.

- ¿Qué aprendiste al corregirlo?
Aprendí que iniciar sesión no es suficiente para autorizar ciertas acciones y que es necesario realizar una validación adicional antes de ejecutarlas.

- ¿Qué harías distinto la próxima vez?
Planificaría desde el inicio todas las validaciones necesarias para evitar correcciones posteriores.
> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion29.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion29_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion29.html

---
**Firma digital:** [EuniceUT]
