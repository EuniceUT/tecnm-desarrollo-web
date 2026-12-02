# Bitácora de Requerimientos y Auditoría IA — Sesión 20
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Hito 2: API con Inyección de Dependencias, Auth JWT y RBAC  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Integración de autenticación y autorización en API  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue comprender cómo conectar todo el flujo de seguridad de la API. No solo había que validar los datos del usuario, sino también generar el token, verificarlo en las rutas protegidas y comprobar que cada usuario tuviera los permisos correctos según su rol. Además, fue necesario asegurar que las contraseñas no se almacenaran ni se mostraran en texto plano.


---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Utilizar Python, FastAPI y Google Colab para desarrollar una API segura con JWT y RBAC. |
| **Rol (R)** | La IA será un asistente técnico que me guiará en la implementación y revisión de la seguridad de mi API. |
| **Especificación (E)** | Implementar registro, login, perfil protegido y panel de administrador, utilizando contraseñas hasheadas, tokens JWT y roles, con respuestas HTTP 200, 201, 401 y 403. |
| **Output (O)** | Obtener app.py funcional, 7/7 pruebas en verde, bitácora de auditoría, cuaderno ejecutado y tag v0.2-hito2. |

### 2.2 Prompt Estructurado
```text
[
Desarrolla una API en FastAPI con autenticación y autorización basada en JWT.
Requisitos:
- Crear un endpoint POST /api/registro para registrar usuarios.
- Almacenar contraseñas mediante hash y nunca devolverlas en las respuestas.
- Crear un endpoint POST /api/token para autenticar usuarios y generar un token JWT.
- Incluir el rol del usuario dentro del token.
- Crear un endpoint GET /api/perfil accesible únicamente para usuarios autenticados.
- Crear un endpoint GET /api/admin/panel accesible solo para administradores.
- Los usuarios normales deben recibir HTTP 403 al intentar acceder al panel administrativo.
- Las peticiones sin token deben recibir HTTP 401.
- Utilizar FastAPI, Pydantic y dependencias para validar la autenticación y autorización.
]
```

---

## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone

app = FastAPI(title="API Hito 2 - Seguridad")

# -----------------------------
# 1. Configuración de seguridad
# -----------------------------
SECRET_KEY = "clave-laboratorio-sesion20-cambiar"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto"
)

bearer_scheme = HTTPBearer(auto_error=False)

# -----------------------------
# 2. Modelos de datos
# -----------------------------
class UsuarioEntrada(BaseModel):
    usuario: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6, max_length=100)

class UsuarioRespuesta(BaseModel):
    usuario: str
    rol: str

class TokenRespuesta(BaseModel):
    access_token: str
    token_type: str

# -----------------------------
# 3. Almacenamiento en memoria
# -----------------------------
usuarios = {}

# Administrador precargado
usuarios["admin"] = {
    "password_hash": pwd_context.hash("admin123"),
    "rol": "admin"
}

# -----------------------------
# 4. Funciones de seguridad
# -----------------------------
def verificar_password(password, password_hash):
    return pwd_context.verify(password, password_hash)

def crear_token(usuario, rol):
    datos = {
        "sub": usuario,
        "rol": rol,
        "exp": datetime.now(timezone.utc)
               + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }

    return jwt.encode(datos, SECRET_KEY, algorithm=ALGORITHM)

# -----------------------------
# 5. Dependencia: usuario autenticado
# -----------------------------
def obtener_usuario_actual(
    credenciales: HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
    if credenciales is None:
        raise HTTPException(
            status_code=401,
            detail="Token requerido",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        payload = jwt.decode(
            credenciales.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        nombre_usuario = payload.get("sub")
        rol = payload.get("rol")

        if not nombre_usuario or not rol:
            raise HTTPException(
                status_code=401,
                detail="Token inválido",
                headers={"WWW-Authenticate": "Bearer"}
            )

        usuario = usuarios.get(nombre_usuario)

        if usuario is None or usuario["rol"] != rol:
            raise HTTPException(
                status_code=401,
                detail="Token inválido",
                headers={"WWW-Authenticate": "Bearer"}
            )

        return {
            "usuario": nombre_usuario,
            "rol": rol
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"}
        )

# -----------------------------
# 6. Dependencia: solo administrador
# -----------------------------
def obtener_admin(
    usuario_actual: dict = Depends(obtener_usuario_actual)
):
    if usuario_actual["rol"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="No tienes permisos de administrador"
        )

    return usuario_actual

# -----------------------------
# 7. Registro
# -----------------------------
@app.post("/api/registro", status_code=201)
def registrar_usuario(datos: UsuarioEntrada):
    if datos.usuario in usuarios:
        raise HTTPException(
            status_code=409,
            detail="El usuario ya existe"
        )

    usuarios[datos.usuario] = {
        "password_hash": pwd_context.hash(datos.password),
        "rol": "user"
    }

    return {
        "usuario": datos.usuario,
        "mensaje": "Usuario registrado"
    }

# -----------------------------
# 8. Login y generación de JWT
# -----------------------------
@app.post("/api/token", response_model=TokenRespuesta)
def login(datos: UsuarioEntrada):
    usuario = usuarios.get(datos.usuario)

    if usuario is None or not verificar_password(
        datos.password,
        usuario["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Usuario o contraseña incorrectos"
        )

    token = crear_token(datos.usuario, usuario["rol"])

    return {
        "access_token": token,
        "token_type": "bearer"
    }

# -----------------------------
# 9. Perfil protegido
# -----------------------------
@app.get("/api/perfil")
def perfil(
    usuario_actual: dict = Depends(obtener_usuario_actual)
):
    return {
        "usuario": usuario_actual["usuario"],
        "rol": usuario_actual["rol"]
    }

# -----------------------------
# 10. Panel administrativo
# -----------------------------
@app.get("/api/admin/panel")
def panel_admin(
    administrador: dict = Depends(obtener_admin)
):
    return {
        "mensaje": "Acceso autorizado al panel administrativo",
        "usuario": administrador["usuario"],
        "rol": administrador["rol"]
    }
```

---
## Evidencia Verificador

==============================================================================

VERIFICACIÓN DEL RESULTADO · 7 casos · app.py

==============================================================================

✅ 01. Registro sin filtrar contraseñas

✅ 02. Login del usuario registrado

✅ 03. El usuario accede a su perfil

✅ 04. El usuario no entra al panel admin

✅ 05. El administrador obtiene su token

✅ 06. El administrador entra al panel

✅ 07. Sin token no hay acceso

------------------------------------------------------------------------------

RESULTADO: 7/7 casos correctos. ¡Resultado logrado!


## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Suite de pruebas con usuarios legítimos e intrusos

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La implementación funcionó correctamente durante las pruebas. Sin embargo, la verificación permitió confirmar que no basta con que un usuario esté autenticado para acceder a cualquier recurso. También era necesario validar su rol para distinguir entre usuarios normales y administradores. Gracias a ello se comprobó que el panel administrativo responde con HTTP 403 cuando un usuario sin privilegios intenta acceder y con HTTP 200 cuando el acceso corresponde a un administrador autorizado.

---
**Firma digital:** [EuniceUT]
