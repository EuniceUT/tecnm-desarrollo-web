# Bitácora de la Sesión 33 — Servidores ASGI / WSGI en Producción (Uvicorn / Nginx)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu configuración de producción se verá así

> La implementación cumplió con los requisitos establecidos para producción. Gunicorn fue configurado utilizando la fórmula de workers solicitada, Nginx quedó configurado como proxy inverso hacia la aplicación, se habilitó la compresión gzip, se definió un límite para el tamaño de las solicitudes y el arranque de la aplicación se realizó mediante Gunicorn sin utilizar la opción --reload.


```text
[
✅ Gunicorn usa la fórmula de workers
✅ Nginx hace proxy y limita el cuerpo
✅ Arranque de producción sin reload
------------------------------------------------------------------------------
RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

✅ La fórmula de workers es la esperada
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] Gunicorn usa la fórmula de workers
- [x] Nginx hace proxy y limita el cuerpo
- [x] Arranque de producción sin reload
- [x] La fórmula de workers es la esperada

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Preparar una aplicación FastAPI para un entorno de producción utilizando Gunicorn y Uvicorn como servidores de aplicación, junto con Nginx como proxy inverso. La configuración debe permitir una mejor gestión de las solicitudes, optimizar el uso de los recursos del servidor y evitar configuraciones destinadas únicamente al desarrollo. |
| **Rol** | Actúa como un ingeniero backend especializado en despliegue de aplicaciones web con FastAPI. Tu responsabilidad es configurar correctamente los componentes necesarios para ejecutar la aplicación en producción de forma segura y eficiente. |
| **Especificación** | Incluir un archivo de configuración para Gunicorn utilizando la fórmula 2 * CPU + 1 para calcular los workers y empleando uvicorn.workers.UvicornWorker. Además, debe configurarse Nginx para escuchar en el puerto 80, realizar proxy hacia la aplicación, activar compresión gzip y limitar el tamaño de las peticiones. El arranque debe realizarse mediante un script que utilice Gunicorn y que no contenga la opción --reload. |
| **Output** | Se espera generar los archivos gunicorn_conf.py, nginx.conf y start.sh, cumpliendo con los criterios de producción establecidos y pasando correctamente todas las verificaciones automáticas del laboratorio. |

### Prompt que utilicé

```text
[
Actúa como un ingeniero backend especializado en despliegue de aplicaciones FastAPI en producción.
Crea los archivos gunicorn_conf.py, nginx.conf y start.sh para una aplicación desarrollada con FastAPI.
La configuración de Gunicorn debe utilizar la fórmula 2 * CPU + 1 para definir los workers, emplear uvicorn.workers.UvicornWorker, escuchar en el puerto 8000 y definir un tiempo de espera adecuado. Nginx debe escuchar en el puerto 80, realizar proxy hacia la aplicación, habilitar gzip y establecer un límite para el tamaño de las solicitudes. El script de arranque debe iniciar la aplicación con Gunicorn y no debe incluir la opción --reload.
]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
  Decidí separar la configuración en tres archivos independientes: uno para Gunicorn, otro para Nginx y otro para el arranque de la aplicación. Esto facilita la organización y permite modificar cada componente sin afectar los demás.
  
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
  En esta práctica no se trabajó directamente con validaciones de la API. La configuración se enfocó en la infraestructura de despliegue, mientras que la lógica de negocio quedó completamente separada del servidor y del proxy inverso.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
  Agregaría documentación técnica sobre la arquitectura de despliegue, diagramas de la comunicación entre Nginx, Gunicorn y Uvicorn, así como instrucciones de instalación para facilitar la administración del servicio.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
  El primer problema fue relacionado con la fórmula de los workers en Gunicorn, ya que inicialmente no se estaba utilizando exactamente la expresión requerida por el contrato.

- ¿Qué aprendiste al corregirlo?
  Aprendí que la cantidad de workers no debe elegirse al azar, sino basarse en la capacidad del procesador para lograr un mejor equilibrio entre rendimiento y consumo de recursos.
  
- ¿Qué harías distinto la próxima vez?
  Revisaría con mayor detalle todos los requisitos del contrato antes de comenzar la implementación para asegurar que cada parámetro solicitado se encuentre correctamente configurado desde el inicio.


> 

## 6. Evidencia

- **Commit:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion33.md]
- **Cuaderno ejecutado:** [https://github.com/EuniceUT/tecnm-desarrollo-web/blob/main/auditorias/sesion33_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion33.html

---
**Firma digital:** [EuniceUT]
