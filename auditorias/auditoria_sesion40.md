# Bitácora de la Sesión 40 — Hito 4: Demostración API Full-Stack en Producción con SPA

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [10/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu demostración final se verá así

> Logré integrar en una sola aplicación los componentes desarrollados durante el curso: persistencia de datos, autenticación de usuarios, control de roles, configuración CORS, endpoint de salud y un cliente SPA que consume la API. La aplicación permitió crear y consultar libros, autenticar usuarios, validar permisos y responder correctamente a las solicitudes del cliente.


```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 9 casos · app.py
==============================================================================
✅ 01. El sistema está sano
✅ 02. Se crea un libro persistente
✅ 03. El libro se lista
✅ 04. El usuario se autentica
✅ 05. El usuario consulta su perfil
✅ 06. El usuario no entra al panel admin
✅ 07. El administrador sí entra
✅ 08. El administrador consulta el panel
✅ 09. CORS autoriza al cliente
------------------------------------------------------------------------------

RESULTADO: 9/9 casos correctos. ¡Resultado logrado!
✅ Cliente SPA presente
✅ El cliente consume la API
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El sistema está sano → HTTP 200
- [x] Se crea un libro persistente → HTTP 201
- [x] El libro se lista → HTTP 200
- [x] El usuario se autentica → HTTP 200
- [x] El usuario consulta su perfil → HTTP 200
- [x] El usuario no entra al panel admin → HTTP 403
- [x] El administrador sí entra → HTTP 200
- [x] El administrador consulta el panel → HTTP 200
- [x] CORS autoriza al cliente → HTTP 200
- [x] Cliente SPA presente
- [x] El cliente consume la API

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Desarrollo de una aplicación web full-stack utilizando FastAPI, SQLite, autenticación por token, control de roles, CORS y un cliente SPA en HTML y JavaScript. La aplicación debe demostrar la integración completa de los componentes desarrollados durante el curso. |
| **Rol** | Actuar como desarrollador full-stack encargado de integrar persistencia de datos, autenticación, autorización, monitoreo, CORS y consumo de API desde un cliente SPA. |
| **Especificación** | Implementar una API con SQLite para almacenar libros, autenticación mediante token para los usuarios de prueba ana y admin, consulta de perfil, control de acceso por roles, endpoint de salud, configuración CORS y cliente SPA que consuma la API mediante fetch. |
| **Output** | Archivos app.py, index.html y app.js funcionales, capaces de demostrar el flujo completo de la aplicación mediante una interfaz web y una API protegida. |

### Prompt que utilicé

```text
[Actúa como desarrollador full-stack especializado en FastAPI y JavaScript.
Necesito integrar una aplicación completa que incluya persistencia de datos con SQLite, autenticación mediante token, control de acceso por roles, configuración CORS, endpoint de salud y un cliente SPA que consuma la API.
La aplicación debe permitir crear y listar libros, autenticar usuarios, consultar perfiles y restringir el acceso al panel de administración según el rol del usuario. También debe incluir los usuarios de prueba ana/secreta y admin/admin123.
El cliente debe consumir la API utilizando fetch, mostrar la lista de libros y enviar el token en las solicitudes protegidas.
Genera los archivos app.py, index.html y app.js con una estructura clara, funcional y fácil de entender.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí dividir la solución en tres partes principales: la API (app.py), la interfaz (index.html) y la lógica del cliente (app.js). De esta forma cada componente tiene una responsabilidad clara y es más sencillo identificar errores o realizar cambios

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé en la API las credenciales de acceso, la existencia de los tokens y los permisos de cada usuario antes de permitir el acceso a recursos protegidos. La gestión de la información mostrada en pantalla quedó del lado del cliente SPA.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si otro equipo utilizara esta API, agregaría documentación más completa de los endpoints, manejo de tokens con mayor seguridad y una base de datos más robusta para entornos con varios usuarios simultáneos.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Lo que más atención requirió fue verificar que todos los componentes trabajaran juntos correctamente. Era posible que cada parte funcionara por separado, pero un detalle en la autenticación, el CORS o el cliente podía afectar todo el flujo.

- ¿Qué aprendiste al corregirlo?
Aprendí que una aplicación completa debe validarse de extremo a extremo. No basta con que los endpoints respondan correctamente; también es necesario comprobar que los permisos, el almacenamiento de datos y el cliente funcionen de manera integrada.

- ¿Qué harías distinto la próxima vez?
La próxima vez realizaría pruebas de integración desde etapas más tempranas del desarrollo para detectar inconsistencias antes de llegar a la demostración final

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion40.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion40_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion40.html

---
**Firma digital:** [EuniceUT]
