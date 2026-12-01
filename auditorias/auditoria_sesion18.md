# Bitácora de Requerimientos y Auditoría IA — Sesión 18
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Rate Limiting, Throttling y Prevención de Abuso  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Contador manual de peticiones por IP en memoria  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> 
La mayor dificultad fue entender cómo llevar el control de las peticiones de cada cliente por separado. Al principio pensé en usar un solo contador, pero eso afectaba a todos los usuarios. Después comprendí que era necesario guardar un registro para cada cliente y revisar cuántas peticiones había realizado dentro del tiempo permitido.


---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Desarrollo en Google Colab usando Python 3, FastAPI y respuestas JSON. La aplicación debe controlar cuántas veces un cliente puede acceder al recurso. |
| **Rol (R)** | Desarrollador backend encargado de proteger una API contra el abuso o exceso de peticiones. |
| **Especificación (E)** | Crear la ruta GET /api/recurso. Las primeras tres peticiones deben responder con HTTP 200. La cuarta petición dentro de un minuto debe responder con HTTP 429 e incluir el encabezado Retry-After. |
| **Output (O)** | Respuestas JSON válidas con los códigos HTTP y encabezados definidos por el contrato. |

### 2.2 Prompt Estructurado
```text
[
Contexto:
Estoy trabajando en Google Colab utilizando Python y FastAPI.
Rol:
Actúa como un desarrollador backend especializado en APIs REST y control de tráfico.
Especificación:
Necesito una ruta GET /api/recurso que permita únicamente tres peticiones por cliente dentro de una ventana de 60 segundos. La cuarta petición debe responder con HTTP 429 e incluir el encabezado Retry-After con valor de 60 segundos.
Las primeras tres peticiones deben devolver HTTP 200 con una respuesta JSON válida.
Output:
Genera código Python usando FastAPI y respuestas JSON.
]
```

---

## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import time

app = FastAPI(title="Tu límite de peticiones se verá así")

# Contador por cliente
clientes = {}

LIMITE = 3
VENTANA = 60  # segundos


@app.get("/api/recurso")
def obtener_recurso(request: Request):
    cliente = request.client.host
    ahora = time.time()

    if cliente not in clientes:
        clientes[cliente] = []

    # Mantener solo las peticiones dentro de los últimos 60 segundos
    clientes[cliente] = [
        t for t in clientes[cliente]
        if ahora - t < VENTANA
    ]

    if len(clientes[cliente]) >= LIMITE:
        return JSONResponse(
            status_code=429,
            content={"error": "límite de peticiones alcanzado"},
            headers={"Retry-After": "60"}
        )

    clientes[cliente].append(ahora)

    return {
        "mensaje": "acceso permitido"
    }
```

---
## Evidencia verificador

==============================================================================

VERIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================

✅ 01. Primera petición permitida

✅ 02. Segunda petición permitida

✅ 03. Tercera petición permitida

✅ 04. La cuarta petición se limita

------------------------------------------------------------------------------

RESULTADO: 4/4 casos correctos. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de ráfaga masiva y bloqueo temporal (HTTP 429)

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> 
Durante las pruebas observé que no era suficiente devolver el código HTTP 429 cuando se superaba el límite de peticiones. También era necesario incluir el encabezado Retry-After para indicar cuánto tiempo debía esperar el cliente antes de volver a intentarlo. Después de verificar este detalle, confirmé que el sistema limitaba correctamente las solicitudes sin generar errores internos del servidor.


---
**Firma digital:** [Usuario de GitHub]
