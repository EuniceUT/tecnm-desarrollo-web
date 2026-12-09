from datetime import date

from pydantic import BaseModel, Field, field_validator

from .comunes import EstadoTarea, PrioridadTarea


class TareaCrear(BaseModel):
    """DTO de entrada para crear una tarea dentro de un tablero."""

    titulo: str = Field(
        min_length=1,
        max_length=120,
        description="Título de la tarea (1 a 120 caracteres)",
        examples=["Entregar la propuesta"],
    )
    estado: EstadoTarea = Field(
        default=EstadoTarea.pendiente,
        description="pendiente | en_progreso | hecha",
    )
    prioridad: PrioridadTarea = Field(
        default=PrioridadTarea.media,
        description="baja | media | alta",
    )
    fecha_limite: date | None = Field(
        default=None,
        description="Fecha límite opcional en formato AAAA-MM-DD",
        examples=["2026-12-15"],
    )

    @field_validator("titulo")
    @classmethod
    def titulo_no_vacio(cls, valor: str) -> str:
        valor = valor.strip()
        if not valor:
            raise ValueError("el título no puede estar vacío")
        return valor


class TareaOut(BaseModel):
    """DTO de salida de una tarea."""

    id: int
    tablero_id: int
    titulo: str
    estado: EstadoTarea
    prioridad: PrioridadTarea
    fecha_limite: date | None

    model_config = {"from_attributes": True}
