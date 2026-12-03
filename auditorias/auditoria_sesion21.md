# Bitácora de Requerimientos y Auditoría IA — Sesión 21
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Fundamentos de Persistencia: SQLite / PostgreSQL y Drivers  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Conexión manual y ejecución de sentencias SQL  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue conectar correctamente FastAPI con SQLite y asegurar que los datos se guardaran de forma permanente. También tuve que revisar que los datos enviados en las peticiones POST llegaran completos antes de insertarlos en la base de datos. Al principio era fácil cometer errores al escribir las consultas SQL o al olvidar guardar los cambios con `commit()`.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Aplicación desarrollada en Python con FastAPI en Google Colab. Se utiliza SQLite para guardar la información de forma permanente en un archivo llamado biblioteca.db. |
| **Rol (R)** | Actuar como desarrollador backend encargado de crear una API REST para administrar libros y almacenarlos en una base de datos SQLite. |
| **Especificación (E)** | POST /api/libros recibe título y año, guarda el libro y responde HTTP 201 con el id generado. GET /api/libros devuelve todos los libros almacenados y responde HTTP 200. La tabla debe crearse automáticamente si no existe. |
| **Output (O)** | Respuestas JSON con los datos de los libros y códigos HTTP correctos según el contrato. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador backend experto en FastAPI y SQLite.

Crea una aplicación que genere automáticamente una base de datos llamada biblioteca.db y una tabla llamada libros si no existe.
Implementa las siguientes rutas:
GET /api/libros
- Debe devolver todos los libros almacenados.
- Responder con HTTP 200.
POST /api/libros
- Debe recibir titulo y anio.
- Debe guardar el libro en SQLite.
- Debe responder con HTTP 201 y devolver el id generado.

Utiliza consultas parametrizadas para evitar errores de inserción y guarda los cambios con commit().]
```

---

## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py
from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI(title="Tus libros sobrevivirán al reinicio")

DB_NAME = "biblioteca.db"


# Crear base y tabla al iniciar
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS libros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        anio INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()


init_db()


class Libro(BaseModel):
    titulo: str
    anio: int


@app.get("/api/libros")
def obtener_libros():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT id, titulo, anio FROM libros")
    filas = cursor.fetchall()

    conn.close()

    libros = [
        {
            "id": fila[0],
            "titulo": fila[1],
            "anio": fila[2]
        }
        for fila in filas
    ]

    return {"libros": libros}


@app.post("/api/libros", status_code=201)
def crear_libro(libro: Libro):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO libros (titulo, anio) VALUES (?, ?)",
        (libro.titulo, libro.anio)
    )

    conn.commit()
    nuevo_id = cursor.lastrowid
    conn.close()

    return {
        "id": nuevo_id,
        "titulo": libro.titulo,
        "anio": libro.anio
    }
```

---
## Evidencia Verificación
### 1

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. La base inicia sin libros

✅ 02. El libro se inserta en SQLite

✅ 03. El listado lee la base

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

### 2

✅ La fila existe en el archivo SQLite

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de recuperación ante desconexión de DB

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La IA generó el código para guardar los libros, pero tuve que verificar que la respuesta fuera exactamente 201 Created y que los datos realmente quedaran almacenados en biblioteca.db. La prueba me ayudó a comprobar que la información seguía existiendo incluso después de reiniciar la aplicación.

---
**Firma digital:** [EuniceUT]
