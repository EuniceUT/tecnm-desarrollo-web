# Bitácora de la Sesión 38 — Tareas en Segundo Plano (Background Tasks) Asíncronas

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [10/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu tarea en segundo plano se verá así

> Logré implementar un servicio en FastAPI que procesa reportes utilizando tareas en segundo plano. El endpoint de creación responde inmediatamente con código HTTP 202 y genera un identificador de tarea. Posteriormente, la tarea registra el correo recibido en un archivo de log y permite consultar su estado mediante otro endpoint.

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. El reporte se acepta de inmediato
✅ 02. La tarea se consulta por id
✅ 03. Una tarea inexistente es 404
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ El trabajo quedó registrado en el log
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

✅ Se usa BackgroundTasks
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El reporte se acepta de inmediato → HTTP 202
- [x] La tarea se consulta por id → HTTP 200
- [x] Una tarea inexistente es 404 → HTTP 404
- [x] El trabajo quedó registrado en el log
- [x] Se usa BackgroundTasks

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Desarrollo de aplicaciones web con FastAPI utilizando tareas en segundo plano mediante BackgroundTasks. El sistema debe responder rápidamente al cliente mientras el procesamiento continúa de forma asíncrona. |
| **Rol** | 	Actuar como desarrollador backend encargado de implementar un servicio que procese reportes en segundo plano y permita consultar su estado posteriormente. |
| **Especificación** | Crear un endpoint POST /api/reportes que reciba un correo electrónico y responda con código 202, generando una tarea en proceso. Utilizar BackgroundTasks para registrar el correo en un archivo de log y actualizar el estado de la tarea. Implementar GET /api/reportes/{tarea_id} para consultar el estado de la tarea y devolver 404 cuando no exista. |
| **Output** | Archivo app.py funcional con rutas, validaciones, manejo de errores y procesamiento en segundo plano mediante FastAPI. |

### Prompt que utilicé

```text
[
Actúa como desarrollador backend especializado en FastAPI.
Necesito implementar un servicio que procese reportes en segundo plano utilizando BackgroundTasks.
Debe existir un endpoint POST /api/reportes que reciba un correo electrónico, genere un identificador de tarea, responda con HTTP 202 y estado "en_proceso". El trabajo debe ejecutarse después de enviar la respuesta y registrar el correo en un archivo llamado reportes.log.
También debe existir un endpoint GET /api/reportes/{tarea_id} que permita consultar el estado de la tarea, respondiendo con estado "completado" cuando exista y con HTTP 404 cuando el identificador no sea válido.
Genera un archivo app.py completo, funcional y fácil de entender.
]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí una estructura simple utilizando un diccionario en memoria para almacenar temporalmente el estado de las tareas, ya que era suficiente para los requisitos de la práctica.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
Validé que el identificador de la tarea existiera antes de devolver información al cliente. El procesamiento del reporte y la actualización del estado se dejaron a la tarea en segundo plano.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si otro equipo fuera a consumir esta API, agregaría persistencia en una base de datos para conservar las tareas incluso después de reiniciar la aplicación y permitir un seguimiento más robusto.


> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno de los casos principales falló al final, pero fue importante verificar que la tarea realmente escribiera información en el archivo reportes.log y no solo devolviera respuestas correctas.

- ¿Qué aprendiste al corregirlo?
Aprendí que una tarea en segundo plano debe ejecutarse después de responder al cliente, ya que si el trabajo se realiza antes se pierde el beneficio de la respuesta inmediata.

- ¿Qué harías distinto la próxima vez?
La próxima vez revisaría desde el inicio todos los criterios de aceptación para asegurar que tanto la funcionalidad como las evidencias solicitadas queden cubiertas desde la primera implementación.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion38.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion38_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion38.html

---
**Firma digital:** [EuniceUT]
