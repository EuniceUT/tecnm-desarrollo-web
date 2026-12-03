# Bitácora de Requerimientos y Auditoría IA — Sesión 22
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Modelado Relacional (1:1, 1:N, N:M) con ORMs  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Definición de tablas relacionales en código  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue comprender cómo relacionar correctamente las tablas de autores y libros utilizando SQLAlchemy. También tuve que verificar que al crear un libro se asociara al autor correcto mediante autor_id y asegurarme de que las respuestas HTTP devolvieran la estructura exacta que esperaba el contrato.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Aplicación desarrollada con FastAPI, Python 3 y SQLAlchemy ORM utilizando SQLite como base de datos local. |
| **Rol (R)** | Desarrollador backend encargado de modelar relaciones entre entidades y exponerlas mediante una API REST. |
| **Especificación (E)** | Crear los modelos Autor y Libro con una relación 1:N mediante ForeignKey y relationship, permitiendo registrar autores y libros asociados, además de consultar los datos relacionados. |
| **Output (O)** | Código funcional con modelos ORM, esquemas Pydantic, respuestas JSON y códigos HTTP adecuados. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador backend experto en FastAPI y SQLAlchemy.
Crea una API utilizando SQLite y SQLAlchemy ORM.
Requisitos:
- Crear un modelo Autor con id y nombre.
- Crear un modelo Libro con id, titulo, anio y autor_id.
- Definir una relación 1:N entre Autor y Libro usando ForeignKey y relationship.
- Implementar POST /api/autores para crear autores.
- Implementar POST /api/autores/{id}/libros para crear libros asociados a un autor.
- Implementar GET /api/autores/{id} para devolver un autor con sus libros.
- Implementar GET /api/libros para listar todos los libros.
- Utilizar respuestas JSON y códigos HTTP 200 y 201 según corresponda.]
```

---

## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

app = FastAPI(title="Tu relación autor → libros se verá así")

DATABASE_URL = "sqlite:///./biblioteca.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


# MODELOS ORM

class Autor(Base):
    __tablename__ = "autores"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)

    libros = relationship("Libro", back_populates="autor")


class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    anio = Column(Integer, nullable=False)

    autor_id = Column(Integer, ForeignKey("autores.id"))

    autor = relationship("Autor", back_populates="libros")


Base.metadata.create_all(bind=engine)


# ESQUEMAS

class AutorCreate(BaseModel):
    nombre: str


class LibroCreate(BaseModel):
    titulo: str
    anio: int


# ENDPOINTS

@app.post("/api/autores", status_code=201)
def crear_autor(datos: AutorCreate):
    db = SessionLocal()

    autor = Autor(nombre=datos.nombre)

    db.add(autor)
    db.commit()
    db.refresh(autor)

    resultado = {
        "id": autor.id,
        "nombre": autor.nombre
    }

    db.close()

    return resultado


@app.post("/api/autores/{autor_id}/libros", status_code=201)
def crear_libro(autor_id: int, datos: LibroCreate):
    db = SessionLocal()

    autor = db.query(Autor).filter(Autor.id == autor_id).first()

    if not autor:
        db.close()
        raise HTTPException(status_code=404, detail="Autor no encontrado")

    libro = Libro(
        titulo=datos.titulo,
        anio=datos.anio,
        autor_id=autor_id
    )

    db.add(libro)
    db.commit()
    db.refresh(libro)

    resultado = {
        "id": libro.id,
        "titulo": libro.titulo,
        "anio": libro.anio,
        "autor_id": libro.autor_id
    }

    db.close()

    return resultado


@app.get("/api/autores/{autor_id}")
def obtener_autor(autor_id: int):
    db = SessionLocal()

    autor = db.query(Autor).filter(Autor.id == autor_id).first()

    if not autor:
        db.close()
        raise HTTPException(status_code=404, detail="Autor no encontrado")

    resultado = {
        "id": autor.id,
        "nombre": autor.nombre,
        "libros": [
            {
                "id": libro.id,
                "titulo": libro.titulo
            }
            for libro in autor.libros
        ]
    }

    db.close()

    return resultado


@app.get("/api/libros")
def listar_libros():
    db = SessionLocal()

    libros = db.query(Libro).all()

    resultado = {
        "libros": [
            {
                "id": libro.id,
                "titulo": libro.titulo
            }
            for libro in libros
        ]
    }

    db.close()

    return resultado
```

---
## Evidencia Verificación
### 1

==============================================================================

VERIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================

✅ 01. Se crea el autor

✅ 02. Se crea el libro asociado

✅ 03. El autor devuelve sus libros

✅ 04. El listado de libros funciona

------------------------------------------------------------------------------

RESULTADO: 4/4 casos correctos. ¡Resultado logrado!

### 2

✅ La relación ORM está declarada

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de integridad referencial y cascadas

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> No encontré fallas graves de seguridad, pero la verificación me ayudó a confirmar que el endpoint del autor debía devolver los libros dentro del campo libros. Inicialmente me enfoqué en crear los registros correctamente, pero el contrato también exigía mostrar la relación entre las entidades en la respuesta.

---
**Firma digital:** [EuniceUT]
