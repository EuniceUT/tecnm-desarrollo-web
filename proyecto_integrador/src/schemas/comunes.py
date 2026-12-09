from enum import Enum


class EstadoTarea(str, Enum):
    """Valores permitidos para el estado de una tarea (regla del dominio)."""

    pendiente = "pendiente"
    en_progreso = "en_progreso"
    hecha = "hecha"


class PrioridadTarea(str, Enum):
    """Valores permitidos para la prioridad de una tarea (regla del dominio)."""

    baja = "baja"
    media = "media"
    alta = "alta"
