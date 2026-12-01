# Bitácora de Requerimientos y Auditoría IA — Sesión 01
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Encuadre, Diagnóstico HTTP y Servidor en Colab  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Procesamiento manual de JSON de petición sin IA  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue entender cómo validar correctamente los datos que llegan en formato JSON. Al principio no tenía claro cómo detectar cuando el mensaje estaba incompleto o cuando el JSON estaba mal escrito. También me costó identificar qué código HTTP debía devolver el servidor en cada caso

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Desarrollo en Google Colab usando Python, FastAPI y Pydantic. El servidor debe responder mediante HTTP y manejar datos JSON. |
| **Rol (R)** | Actuar como desarrollador backend encargado de construir una API sencilla y funcional. |
| **Especificación (E)** | Crear la ruta GET /api/estado que devuelva información del servidor y la ruta POST /api/eco que reciba un mensaje y lo regrese. Debe manejar errores de validación devolviendo HTTP 422 y rechazar métodos incorrectos con HTTP 405. |
| **Output (O)** | Respuestas en formato JSON con los códigos HTTP solicitados por el contrato |

### 2.2 Prompt Estructurado
```text
[
Contexto:
Estoy trabajando en Google Colab utilizando Python y FastAPI.
Rol:
Actúa como un desarrollador backend especializado en APIs REST.
Especificación:
Necesito una API con dos endpoints:
1. GET /api/estado que devuelva:
{"servidor":"ok","curso":"DAB-2201"}
2. POST /api/eco que reciba:
{"mensaje":"texto"}
y responda:
{"mensaje":"texto","recibido":true}
Debe devolver HTTP 422 cuando el JSON sea inválido y HTTP 405 cuando se utilice un método no permitido.
Output:
Genera código Python usando FastAPI y Pydantic.
]
```

---

## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Tu servidor responderá exactamente así")

# Implementa aquí el contrato declarado en el reto.
# Tú decides los modelos, las rutas, las validaciones y el manejo de errores.

class Mensaje(BaseModel):
    mensaje: str


@app.get("/api/estado")
def estado():
    return {
        "servidor": "ok",
        "curso": "DAB-2201"
    }


@app.post("/api/eco")
def eco(datos: Mensaje):
    return {
        "mensaje": datos.mensaje,
        "recibido": True
    }
```

---
## Evidencia Verificador

==============================================================================

VERIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================

✅ 01. El servidor está vivo y responde JSON

✅ 02. El eco devuelve el mensaje recibido

✅ 03. Un JSON roto no tumba el servidor

✅ 04. El método incorrecto se rechaza con 405

------------------------------------------------------------------------------

RESULTADO: 4/4 casos correctos. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de códigos de estado HTTP 200, 400 y 422

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Durante las pruebas me di cuenta de que no basta con que la API responda correctamente cuando todo sale bien. También debe manejar errores. Lo que más revisé fue que un JSON mal escrito devolviera el código 422 y que una petición con un método no permitido devolviera 405. Gracias a la verificación pude confirmar que el servidor no generaba errores 500, lo que significa que los errores estaban siendo controlados correctamente.

---
**Firma digital:** [EuniceUT]
