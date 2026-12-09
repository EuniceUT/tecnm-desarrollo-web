from pydantic import BaseModel, Field


class UsuarioCrear(BaseModel):
    """DTO de entrada para registrar un usuario."""

    usuario: str = Field(
        min_length=3,
        max_length=30,
        pattern=r"^[a-zA-Z0-9._-]+$",
        description="Nombre de usuario: 3 a 30 caracteres (letras, números, . _ -)",
        examples=["amanda"],
    )
    password: str = Field(
        min_length=6,
        max_length=72,
        description="Contraseña: mínimo 6 caracteres (se guarda hasheada)",
    )


class LoginEntrada(BaseModel):
    """DTO de entrada para iniciar sesión."""

    usuario: str
    password: str


class UsuarioOut(BaseModel):
    """DTO de salida de un usuario. Nunca incluye password_hash."""

    id: int
    usuario: str
    rol: str

    model_config = {"from_attributes": True}


class TokenOut(BaseModel):
    """DTO de salida del login."""

    access_token: str
    token_type: str = "bearer"
