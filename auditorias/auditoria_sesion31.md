# Bitácora de la Sesión 31 — Contenedorización Básica con Docker y Dockerfiles

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [09/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu imagen se construirá y ejecutará así

> La verificación finalizó correctamente y todos los criterios fueron aprobados.

```text
[
✅ Dockerfile reproducible y sin secretos
✅ Usuario sin privilegios y arranque con uvicorn
✅ Contexto de construcción limpio
✅ Dependencias declaradas
------------------------------------------------------------------------------
RESULTADO: 4/4 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] Dockerfile reproducible y sin secretos
- [x] Usuario sin privilegios y arranque con uvicorn
- [x] Contexto de construcción limpio
- [x] Dependencias declaradas

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | API desarrollada con FastAPI en Python 3.11. Debe ejecutarse dentro de Docker, usar el puerto 8000 y no incluir archivos privados como .env. |
| **Rol** | Actuar como desarrollador encargado de crear una imagen Docker segura, ligera y fácil de ejecutar en cualquier equipo. |
| **Especificación** | La aplicación debe iniciar con uvicorn, instalar dependencias desde requirements.txt, ejecutarse con un usuario sin privilegios y excluir archivos innecesarios del contenedor. |
| **Output** | Archivos requirements.txt, Dockerfile y .dockerignore válidos para construir y ejecutar la API correctamente. |

### Prompt que utilicé

```text
[Actúa como un desarrollador especializado en Docker y FastAPI.

Crea los archivos requirements.txt, Dockerfile y .dockerignore para una API desarrollada con FastAPI.
La imagen debe usar Python 3.11 slim, instalar las dependencias desde requirements.txt antes de copiar el código, ejecutarse con un usuario sin privilegios llamado appuser, iniciar con uvicorn en el puerto 8000 y excluir los archivos .git, __pycache__ y .env.
]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?

Elegí una estructura simple con los archivos requirements.txt, Dockerfile y .dockerignore porque es suficiente para cumplir los objetivos de la práctica y facilita el mantenimiento del proyecto.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?

Validé que las dependencias necesarias estuvieran declaradas y que la aplicación iniciara correctamente. La lógica de negocio quedó separada de la configuración de Docker.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Agregaría documentación más detallada, variables de entorno bien definidas y un proceso de despliegue automatizado para facilitar el trabajo del equipo.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Inicialmente faltaba configurar correctamente el usuario sin privilegios dentro del Dockerfile.

- ¿Qué aprendiste al corregirlo?
Aprendí que ejecutar aplicaciones con un usuario diferente de root mejora la seguridad del contenedor.

- ¿Qué harías distinto la próxima vez?
Revisaría desde el principio todos los requisitos del contrato para evitar correcciones posteriores y ahorrar tiempo.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion31.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion31_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion31.html

---
**Firma digital:** [EuniceUT]
