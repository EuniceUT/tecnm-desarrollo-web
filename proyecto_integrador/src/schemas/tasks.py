from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


EstadoTarea = Literal["pendiente", "en_progreso", "hecha"]
PrioridadTarea = Literal["baja", "media", "alta"]


class TareaCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=120, examples=["Preparar el contrato OpenAPI"])
    estado: EstadoTarea = "pendiente"
    prioridad: PrioridadTarea = "media"

    @field_validator("titulo")
    @classmethod
    def limpiar_titulo(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El título no puede estar vacío")
        return value


class TareaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    tablero_id: int
    titulo: str
    estado: EstadoTarea
    prioridad: PrioridadTarea
    creado_en: datetime


class TareaList(BaseModel):
    tareas: list[TareaOut]
