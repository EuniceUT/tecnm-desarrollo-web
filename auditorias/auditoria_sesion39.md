# Bitácora de la Sesión 39 — Monitoreo, Métricas de Salud (/health) y Profiling Web

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [10/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu healthcheck se verá así

> Logré implementar un sistema básico de monitoreo utilizando FastAPI. Se creó un endpoint de salud que verifica el estado del servicio y simula la validación de una dependencia de base de datos. También se implementó un endpoint de métricas que muestra información básica sobre el tiempo de actividad y la versión de la aplicación.

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. El servicio sano responde 200
✅ 02. El fallo simulado responde 503
✅ 03. Las métricas están disponibles
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!]
```

## 2. Criterios de aceptación

- [X] El servicio sano responde 200 → HTTP 200
- [X] El fallo simulado responde 503 → HTTP 503
- [X] Las métricas están disponibles → HTTP 200

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Desarrollo de aplicaciones web con FastAPI implementando monitoreo básico mediante endpoints de salud y métricas. El servicio debe verificar tanto el estado de la aplicación como la disponibilidad de una dependencia simulada de base de datos. |
| **Rol** | Actuar como desarrollador backend encargado de implementar endpoints de monitoreo que permitan verificar el estado de la API y exponer métricas básicas de funcionamiento. |
| **Especificación** | Crear el endpoint GET /health que responda con estado saludable cuando la base de datos esté disponible y con error cuando se simule una falla. Implementar GET /api/metricas para devolver el tiempo de actividad y la versión de la aplicación. Las respuestas deben utilizar los códigos HTTP adecuados y no exponer información sensible. |
| **Output** | Archivo app.py funcional con endpoints de healthcheck y métricas, utilizando FastAPI y respuestas JSON compatibles con el contrato solicitado. |

### Prompt que utilicé

```text
[Actúa como desarrollador backend especializado en FastAPI.
Necesito implementar un sistema básico de monitoreo para una API.
Debe existir un endpoint GET /health que verifique el estado del servicio y una dependencia de base de datos simulada. Cuando todo funcione correctamente debe responder con HTTP 200 y los campos status, db y version. Si se recibe el parámetro simular_fallo=true debe responder con HTTP 503 indicando que la dependencia no está disponible.
También debe existir un endpoint GET /api/metricas que devuelva información básica de monitoreo, incluyendo uptime y version.
Genera un archivo app.py completo, funcional y fácil de entender, sin exponer información sensible.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí separar la lógica de verificación de la base de datos en una función independiente para que el endpoint /health se mantuviera más limpio y fuera más fácil reemplazar la simulación por una conexión real en el futuro.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde de la API validé el parámetro simular_fallo para controlar el comportamiento del endpoint de salud. La comprobación del estado de la dependencia quedó dentro de la lógica del servicio.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si otro equipo fuera a consumir esta API, agregaría documentación más detallada de los endpoints y ampliaría las métricas disponibles para incluir información como número de solicitudes o tiempo promedio de respuesta.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Al principio tuve que asegurarme de que el endpoint /health devolviera exactamente los códigos HTTP solicitados para cada escenario, ya que una respuesta correcta con un código incorrecto seguiría fallando la verificación.

- ¿Qué aprendiste al corregirlo?
Aprendí que un healthcheck no solo debe indicar que la aplicación está encendida, sino también comprobar el estado de las dependencias importantes para que el monitoreo sea más útil.

- ¿Qué harías distinto la próxima vez?
La próxima vez revisaría desde el inicio todos los valores esperados por el contrato, especialmente los códigos de estado HTTP y los campos exactos que debe contener cada respuesta.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion39.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion39_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion39.html

---
**Firma digital:** [EuniceUT]
