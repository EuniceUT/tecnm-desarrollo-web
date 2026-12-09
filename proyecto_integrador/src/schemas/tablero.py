from pydantic import BaseModel, Field, field_validator


class TableroCrear(BaseModel):
    """DTO de entrada para crear un tablero."""

    nombre: str = Field(
        min_length=1,
        max_length=80,
        description="Nombre del tablero (1 a 80 caracteres)",
        examples=["Proyecto integrador"],
    )
    descripcion: str | None = Field(
        default=None,
        max_length=500,
        description="Descripción opcional (máximo 500 caracteres)",
        examples=["Organización de pendientes del curso"],
    )

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, valor: str) -> str:
        valor = valor.strip()
        if not valor:
            raise ValueError("el nombre no puede estar vacío")
        return valor


class TableroOut(BaseModel):
    """DTO de salida de un tablero (nunca expone datos internos)."""

    id: int
    nombre: str
    descripcion: str | None
    usuario_id: int

    model_config = {"from_attributes": True}
