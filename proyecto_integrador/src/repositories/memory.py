"""Repositorio en memoria conservado como implementación de los hitos 1 y 2."""

from dataclasses import dataclass, field
from threading import RLock


@dataclass
class RepositorioEnMemoria:
    """Almacenamiento volátil sencillo para demostrar el contrato inicial."""

    tableros: dict[int, dict] = field(default_factory=dict)
    tareas: dict[int, dict] = field(default_factory=dict)
    usuarios: dict[int, dict] = field(default_factory=dict)
    _siguiente_tablero: int = 1
    _siguiente_tarea: int = 1
    _siguiente_usuario: int = 1
    _lock: RLock = field(default_factory=RLock, repr=False)

    def crear_tablero(self, nombre: str, usuario_id: int) -> dict:
        with self._lock:
            tablero = {
                "id": self._siguiente_tablero,
                "nombre": nombre,
                "usuario_id": usuario_id,
                "total_tareas": 0,
            }
            self.tableros[tablero["id"]] = tablero
            self._siguiente_tablero += 1
            return tablero.copy()

    def agregar_tarea(self, tablero_id: int, titulo: str, estado: str, prioridad: str) -> dict:
        with self._lock:
            tarea = {
                "id": self._siguiente_tarea,
                "tablero_id": tablero_id,
                "titulo": titulo,
                "estado": estado,
                "prioridad": prioridad,
            }
            self.tareas[tarea["id"]] = tarea
            self.tableros[tablero_id]["total_tareas"] += 1
            self._siguiente_tarea += 1
            return tarea.copy()

    def snapshot(self) -> tuple[dict[int, dict], dict[int, dict]]:
        with self._lock:
            return (
                {key: value.copy() for key, value in self.tableros.items()},
                {key: value.copy() for key, value in self.tareas.items()},
            )
