# Bitácora de la Sesión 32 — Despliegue en la Nube (Render / Codespaces) y Env Vars

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Eunice Esmeralda Uitzil Tuz]  
**Matrícula:** [23531107]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [09/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu configuración se verá así

> La implementación cumplió con todos los criterios de aceptación. La ruta /api/config devolvió correctamente la configuración no sensible con estado HTTP 200, las variables obligatorias provocaron un error cuando no estaban definidas, las variables quedaron documentadas en .env.example y el archivo .env fue excluido mediante .gitignore

```text
[
==============================================================================
VERIFICACIÓN DEL RESULTADO · 1 casos · app.py
==============================================================================
✅ 01. La configuración no secreta se expone
------------------------------------------------------------------------------
RESULTADO: 1/1 casos correctos. ¡Resultado logrado!
✅ La configuración obligatoria falla rápido
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
✅ Variables documentadas
✅ .env fuera del repositorio
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] La configuración no secreta se expone → HTTP 200
- [x] La configuración obligatoria falla rápido
- [x] Variables documentadas
- [x] .env fuera del repositorio

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | La práctica consiste en desarrollar una aplicación con FastAPI que gestione su configuración mediante variables de entorno. La solución debe validar los datos necesarios al iniciar y evitar que información sensible sea visible dentro de las respuestas de la API. |
| **Rol** | Actúa como desarrollador backend encargado de implementar una configuración centralizada, segura y fácil de mantener, siguiendo buenas prácticas en el manejo de variables de entorno. |
| **Especificación** | La aplicación debe leer las variables DATABASE_URL y SECRET_KEY como obligatorias, detener la ejecución si alguna falta y utilizar valores predeterminados para ENTORNO (dev) y DEBUG (false). Además, debe ofrecer la ruta GET /api/config, mostrando únicamente información no sensible. |
| **Output** | Se espera una implementación funcional mediante los archivos config.py, .env.example, .gitignore y app.py, cumpliendo las validaciones solicitadas y manteniendo protegidos los secretos de la aplicación. |

### Prompt que utilicé

```text
[Actúa como un desarrollador backend especializado en FastAPI y configuración segura de aplicaciones.
Crea los archivos config.py, app.py, .env.example y .gitignore para una API desarrollada con FastAPI.
La solución debe leer las variables de entorno DATABASE_URL y SECRET_KEY como obligatorias, asignar los valores predeterminados dev para ENTORNO y false para DEBUG, detener la aplicación con un mensaje claro cuando falte alguna variable obligatoria y exponer la ruta GET /api/config mostrando únicamente la configuración no sensible. Además, documenta las variables requeridas en .env.example y evita que el archivo .env se suba al repositorio mediante .gitignore.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
El primer caso que presentó problemas fue la validación de las variables obligatorias, ya que la aplicación continuaba ejecutándose aunque faltaba SECRET_KEY. La verificación detectó que el sistema debía detenerse inmediatamente cuando la configuración requerida no estuviera completa.

- ¿Qué aprendiste al corregirlo?
Aprendí la importancia de validar la configuración desde el arranque de la aplicación. Esto ayuda a detectar errores antes de que el sistema entre en funcionamiento y evita problemas de seguridad o fallos inesperados más adelante.

- ¿Qué harías distinto la próxima vez?
La próxima vez definiría y probaría primero todas las validaciones de las variables de entorno antes de desarrollar el resto de la aplicación. De esa manera podría identificar errores de configuración desde las primeras etapas del desarrollo y ahorrar tiempo en las correcciones posteriores.

> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion32.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion32_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion32.html

---
**Firma digital:** [EuniceUT]
