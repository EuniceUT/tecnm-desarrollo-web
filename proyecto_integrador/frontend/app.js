/* Pantera · Tableros y Tareas — SPA de una página (JavaScript vanilla + fetch).
 *
 * Reglas de la interfaz:
 *  - El JWT vive en sessionStorage (se borra al cerrar la pestaña); no en
 *    localStorage, que sobrevive a la sesión y es más fácil de robar.
 *  - Ninguna acción recarga la página: todo se refresca con fetch + render.
 *  - Los errores 401, 403 y 422 se muestran siempre de forma visible.
 */

"use strict";

const API = ""; // mismo origen que la página

const estado = {
  token: sessionStorage.getItem("token") || null,
  usuario: sessionStorage.getItem("usuario") || null,
  tableros: [],
  tableroActivo: null,
};

// --------------------------------------------------------------- utilidades
const $ = (selector) => document.querySelector(selector);

function aviso(texto, tipo = "info", milisegundos = 6000) {
  const caja = $("#aviso");
  caja.textContent = texto;
  caja.className = `aviso ${tipo}`;
  caja.hidden = false;
  clearTimeout(aviso._temporizador);
  if (milisegundos) {
    aviso._temporizador = setTimeout(() => {
      caja.hidden = true;
    }, milisegundos);
  }
}

function limpiarAviso() {
  $("#aviso").hidden = true;
}

/** Convierte el detalle de FastAPI (string o lista 422) en texto legible. */
function detalleLegible(detalle) {
  if (typeof detalle === "string") return detalle;
  if (Array.isArray(detalle)) {
    return detalle
      .map((e) => `${(e.loc || []).slice(1).join(".") || "campo"}: ${e.msg}`)
      .join("\n");
  }
  return "Error inesperado en la respuesta del servidor.";
}

/** Único punto de acceso a la API: agrega token, JSON y maneja errores. */
async function pedir(ruta, { metodo = "GET", cuerpo } = {}) {
  const headers = {};
  if (cuerpo !== undefined) headers["Content-Type"] = "application/json";
  if (estado.token) headers["Authorization"] = `Bearer ${estado.token}`;

  let respuesta;
  try {
    respuesta = await fetch(API + ruta, {
      method: metodo,
      headers,
      body: cuerpo !== undefined ? JSON.stringify(cuerpo) : undefined,
    });
  } catch {
    throw new Error("No se pudo contactar a la API. ¿Está levantada en el puerto 8000?");
  }

  if (respuesta.status === 204) return { status: 204, datos: null };

  const datos = await respuesta.json().catch(() => null);
  if (!respuesta.ok) {
    const error = new Error(detalleLegible(datos && datos.detail));
    error.status = respuesta.status;
    throw error;
  }
  return { status: respuesta.status, datos };
}

/** Muestra el error según su código y, si es 401, regresa al login. */
function manejarError(error) {
  const codigo = error.status || 0;
  if (codigo === 401) {
    perderSesion("401 · Sesión inválida o expirada. Vuelve a iniciar sesión.");
    return;
  }
  if (codigo === 403) {
    aviso(`403 · No tienes permiso para esta acción.\n${error.message}`, "error");
    return;
  }
  if (codigo === 422) {
    aviso(`422 · Revisa los datos enviados.\n${error.message}`, "error");
    return;
  }
  aviso(`${codigo || "Error"} · ${error.message}`, "error");
}

function perderSesion(mensaje) {
  estado.token = null;
  estado.usuario = null;
  estado.tableros = [];
  estado.tableroActivo = null;
  sessionStorage.removeItem("token");
  sessionStorage.removeItem("usuario");
  mostrarLogin();
  if (mensaje) aviso(mensaje, "error");
}

// ------------------------------------------------------------ vistas
function mostrarLogin() {
  $("#vista-app").hidden = true;
  $("#vista-login").hidden = false;
  $("#usuario-actual").hidden = true;
  $("#btn-salir").hidden = true;
  $("#login-password").value = "";
  $("#login-usuario").focus();
}

function mostrarApp() {
  $("#vista-login").hidden = true;
  $("#vista-app").hidden = false;
  $("#usuario-actual").textContent = `${estado.usuario}`;
  $("#usuario-actual").hidden = false;
  $("#btn-salir").hidden = false;
}

function pestana(modo) {
  const esEntrar = modo === "entrar";
  $("#tab-entrar").classList.toggle("activa", esEntrar);
  $("#tab-registrar").classList.toggle("activa", !esEntrar);
  $("#btn-login").textContent = esEntrar ? "Entrar" : "Crear cuenta y entrar";
  $("#form-login").dataset.modo = modo;
}

// ------------------------------------------------------------ autenticación
async function autenticar(evento) {
  evento.preventDefault();
  const usuario = $("#login-usuario").value.trim();
  const password = $("#login-password").value;
  const modo = $("#form-login").dataset.modo || "entrar";

  if (!usuario || !password) {
    aviso("422 · Escribe usuario y contraseña.", "error");
    return;
  }

  const boton = $("#btn-login");
  boton.disabled = true;
  try {
    if (modo === "registrar") {
      await pedir("/api/registro", {
        metodo: "POST",
        cuerpo: { usuario, password },
      });
      aviso("Cuenta creada correctamente. Iniciando sesión…", "exito");
    }
    const { datos } = await pedir("/api/token", {
      metodo: "POST",
      cuerpo: { usuario, password },
    });
    estado.token = datos.access_token;
    estado.usuario = usuario;
    sessionStorage.setItem("token", datos.access_token);
    sessionStorage.setItem("usuario", usuario);
    limpiarAviso();
    mostrarApp();
    await cargarTableros();
  } catch (error) {
    if (error.status === 401) {
      aviso("401 · Usuario o contraseña incorrectos.", "error");
    } else {
      manejarError(error);
    }
  } finally {
    boton.disabled = false;
  }
}

// ------------------------------------------------------------ tableros
async function cargarTableros(texto = null) {
  try {
    const ruta = texto
      ? `/api/tableros/buscar?texto=${encodeURIComponent(texto)}`
      : "/api/tableros";
    const { datos } = await pedir(ruta);
    estado.tableros = datos;
    renderTableros();
    const sigue = estado.tableros.some((t) => t.id === estado.tableroActivo);
    if (!sigue) {
      estado.tableroActivo = null;
      $("#tablero-activo").textContent = "";
    }
    await cargarTareas(); // refresca la lista de hijos (o el aviso "sin tablero")
  } catch (error) {
    manejarError(error);
  }
}

function renderTableros() {
  const lista = $("#lista-tableros");
  lista.innerHTML = "";
  $("#vacio-tableros").hidden = estado.tableros.length > 0;

  for (const tablero of estado.tableros) {
    const item = document.createElement("li");
    if (tablero.id === estado.tableroActivo) item.classList.add("seleccionado");

    const principal = document.createElement("div");
    principal.className = "elem-principal";
    principal.tabIndex = 0;
    principal.setAttribute("role", "button");

    const titulo = document.createElement("strong");
    titulo.textContent = tablero.nombre;
    const detalle = document.createElement("span");
    detalle.textContent = tablero.descripcion || `#${tablero.id} · sin descripción`;

    principal.append(titulo, detalle);
    principal.addEventListener("click", () => seleccionarTablero(tablero));
    principal.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        seleccionarTablero(tablero);
      }
    });

    item.appendChild(principal);
    lista.appendChild(item);
  }
}

async function seleccionarTablero(tablero) {
  estado.tableroActivo = tablero.id;
  $("#tablero-activo").textContent = `· ${tablero.nombre}`;
  renderTableros();
  await cargarTareas();
}

async function crearTablero(evento) {
  evento.preventDefault();
  const nombre = $("#tablero-nombre").value.trim();
  const descripcion = $("#tablero-descripcion").value.trim();
  if (!nombre) {
    aviso("422 · El nombre del tablero es obligatorio.", "error");
    return;
  }
  try {
    const { datos } = await pedir("/api/tableros", {
      metodo: "POST",
      cuerpo: { nombre, descripcion: descripcion || null },
    });
    evento.target.reset();
    aviso(`Tablero «${datos.nombre}» creado.`, "exito");
    await cargarTableros();
    await seleccionarTablero(datos);
  } catch (error) {
    manejarError(error);
  }
}

async function buscarTableros(evento) {
  evento.preventDefault();
  const texto = $("#busqueda").value.trim();
  $("#btn-limpiar").hidden = texto === "";
  if (!texto) {
    await cargarTableros();
    return;
  }
  await cargarTableros(texto);
}

// ------------------------------------------------------------ tareas
async function cargarTareas() {
  const panel = $("#panel-tarea");
  const lista = $("#lista-tareas");
  const sinTablero = $("#sin-tablero");

  if (!estado.tableroActivo) {
    lista.hidden = true;
    panel.hidden = true;
    sinTablero.hidden = false;
    lista.innerHTML = "";
    return;
  }

  sinTablero.hidden = true;
  try {
    const { datos } = await pedir(`/api/tableros/${estado.tableroActivo}/tareas`);
    renderTareas(datos);
    panel.hidden = false;
  } catch (error) {
    manejarError(error);
  }
}

function renderTareas(tareas = []) {
  const lista = $("#lista-tareas");
  lista.innerHTML = "";
  lista.hidden = false;

  if (tareas.length === 0) {
    const vacio = document.createElement("li");
    vacio.className = "vacio";
    vacio.textContent = "Sin tareas todavía. Crea la primera 👇";
    lista.appendChild(vacio);
    return;
  }

  for (const tarea of tareas) {
    const item = document.createElement("li");

    const info = document.createElement("div");
    info.className = "tarea-info";

    const titulo = document.createElement("strong");
    titulo.textContent = tarea.titulo;

    const etiquetas = document.createElement("div");
    etiquetas.className = "etiquetas";
    const valores = [tarea.estado, tarea.prioridad];
    if (tarea.fecha_limite) valores.push(`límite ${tarea.fecha_limite}`);
    for (const valor of valores) {
      const goma = document.createElement("span");
      goma.className = `etiqueta ${valor}`;
      goma.textContent = valor;
      etiquetas.appendChild(goma);
    }

    info.append(titulo, etiquetas);

    const boton = document.createElement("button");
    boton.type = "button";
    boton.className = "boton peligro";
    boton.textContent = "Eliminar";
    boton.addEventListener("click", () => eliminarTarea(tarea));

    item.append(info, boton);
    lista.appendChild(item);
  }
}

async function crearTarea(evento) {
  evento.preventDefault();
  if (!estado.tableroActivo) return;

  const titulo = $("#tarea-titulo").value.trim();
  const cuerpo = {
    titulo,
    estado: $("#tarea-estado").value,
    prioridad: $("#tarea-prioridad").value,
    fecha_limite: $("#tarea-fecha").value || null,
  };

  try {
    const { datos } = await pedir(
      `/api/tableros/${estado.tableroActivo}/tareas`,
      { metodo: "POST", cuerpo }
    );
    evento.target.reset();
    aviso(`Tarea «${datos.titulo}» creada.`, "exito", 4000);
    await cargarTareas();
  } catch (error) {
    manejarError(error);
  }
}

async function eliminarTarea(tarea) {
  const confirmar = window.confirm(
    `¿Eliminar la tarea «${tarea.titulo}»? Esta acción no se puede deshacer.`
  );
  if (!confirmar) return;

  try {
    await pedir(`/api/tareas/${tarea.id}`, { metodo: "DELETE" });
    aviso("Tarea eliminada.", "exito", 4000);
    await cargarTareas(); // la lista se refresca sin recargar la página
  } catch (error) {
    manejarError(error);
  }
}

// ------------------------------------------------------------ comprobaciones
async function demo401() {
  const tokenGuardado = estado.token;
  estado.token = null; // petición deliberada sin Authorization
  try {
    await pedir("/api/tableros");
    aviso("La API respondió 200 (no se pudo provocar el 401).", "info");
  } catch (error) {
    if (error.status === 401) {
      estado.token = tokenGuardado;
      perderSesion("401 · Sin token la API rechaza el acceso y la SPA regresa al login.");
    } else {
      manejarError(error);
    }
  }
}

async function demo403() {
  const id = Number($("#demo-tarea-id").value);
  if (!id) {
    aviso("422 · Escribe el id de una tarea ajena.", "error");
    return;
  }
  try {
    await pedir(`/api/tareas/${id}`, { metodo: "DELETE" });
    aviso(
      `204 · La tarea ${id} era tuya y se eliminó.`,
      "exito"
    );
    await cargarTareas();
  } catch (error) {
    manejarError(error);
  }
}

// ------------------------------------------------------------ arranque
async function comprobarSalud() {
  const punto = $("#salud");
  try {
    const respuesta = await fetch("/health");
    const datos = await respuesta.json();
    punto.textContent = `API ${datos.status || "ok"}`;
    punto.classList.add("ok");
  } catch {
    punto.textContent = "API caída";
    punto.classList.add("mal");
  }
}

function conectarEventos() {
  $("#tab-entrar").addEventListener("click", () => pestana("entrar"));
  $("#tab-registrar").addEventListener("click", () => pestana("registrar"));
  $("#form-login").addEventListener("submit", autenticar);
  $("#btn-salir").addEventListener("click", () => perderSesion("Sesión cerrada."));

  $("#form-tablero").addEventListener("submit", crearTablero);
  $("#form-tarea").addEventListener("submit", crearTarea);
  $("#form-busqueda").addEventListener("submit", buscarTableros);
  $("#btn-limpiar").addEventListener("click", async () => {
    $("#busqueda").value = "";
    $("#btn-limpiar").hidden = true;
    await cargarTableros();
  });

  $("#btn-demo-401").addEventListener("click", demo401);
  $("#btn-demo-403").addEventListener("click", demo403);
}

async function iniciar() {
  pestana("entrar");
  conectarEventos();
  comprobarSalud();

  if (estado.token) {
    // Un token vencido devuelve 401: `manejarError` regresa al login.
    await cargarTableros();
    if (estado.token) mostrarApp();
  } else {
    mostrarLogin();
  }
}

document.addEventListener("DOMContentLoaded", iniciar);
