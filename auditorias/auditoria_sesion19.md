# Bitácora de Requerimientos y Auditoría IA — Sesión 19
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Sanitización de Entradas, Prevención de XSS e Inyecciones  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Limpieza manual de HTML y caracteres especiales  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue asegurarme de que el texto enviado por el usuario no pudiera ejecutarse como código HTML o JavaScript. Aunque el comentario se recibía correctamente, tuve que verificar que las etiquetas peligrosas como <script> se transformaran en texto seguro antes de guardarse y mostrarse en las respuestas de la API.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Aplicación desarrollada con FastAPI en Python dentro de Google Colab. Se requiere almacenar y devolver comentarios de forma segura evitando la ejecución de código HTML o JavaScript. |
| **Rol (R)** | Desarrollador backend encargado de implementar una API segura para comentarios. |
| **Especificación (E)** | Crear el endpoint POST /api/comentarios que reciba un texto, lo neutralice usando escape HTML y responda con HTTP 201. Crear el endpoint GET /api/comentarios que devuelva todos los comentarios guardados sin etiquetas ejecutables. Mantener el texto normal sin cambios. |
| **Output (O)** | Respuestas en formato JSON. El POST devuelve el comentario creado con id y texto. El GET devuelve un objeto con la lista de comentarios almacenados. |

### 2.2 Prompt Estructurado
```text
[
Desarrolla una API en FastAPI para gestionar comentarios.
Aplica los siguientes requisitos:
- Crear POST /api/comentarios.
- Recibir un JSON con el campo "texto".
- Neutralizar etiquetas HTML y scripts antes de guardar o devolver la información.
- Retornar HTTP 201 con el comentario creado.
- Crear GET /api/comentarios.
- Devolver todos los comentarios almacenados.
- Las respuestas deben estar en formato JSON.
- Ninguna respuesta debe contener etiquetas <script> ejecutables.
- Utilizar Pydantic para validar la entrada
]
```

---

## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py
from fastapi import FastAPI
from pydantic import BaseModel
from html import escape

app = FastAPI(title="Tu API neutralizará el HTML peligroso")

comentarios = []

class ComentarioEntrada(BaseModel):
    texto: str

@app.post("/api/comentarios", status_code=201)
def crear_comentario(data: ComentarioEntrada):
    texto_seguro = escape(data.texto)

    comentario = {
        "id": len(comentarios) + 1,
        "texto": texto_seguro
    }

    comentarios.append(comentario)
    return comentario

@app.get("/api/comentarios")
def listar_comentarios():
    return {"comentarios": comentarios}
```

---
## Evidencia de Verificación
==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. Un comentario normal se guarda

✅ 02. El script se neutraliza

✅ 03. El listado tampoco devuelve scripts

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de inyección de scripts en payloads

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La IA generó una solución funcional para neutralizar scripts mediante el escape de caracteres especiales. Sin embargo, durante las pruebas encontré un problema que no estaba relacionado con la lógica del programa: el archivo app.py no existía porque no había ejecutado la celda que lo generaba. Después de crear correctamente el archivo y ejecutar nuevamente la verificación, todas las pruebas pasaron satisfactoriamente y se confirmó que las etiquetas <script> ya no podían ejecutarse

---
**Firma digital:** [EuniceUT]
