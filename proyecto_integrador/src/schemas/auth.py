from pydantic import BaseModel, ConfigDict, Field, field_validator


class RegistroIn(BaseModel):
    usuario: str = Field(min_length=3, max_length=30, examples=["amanda"])
    password: str = Field(min_length=10, max_length=72, examples=["una-clave-larga"])

    @field_validator("usuario")
    @classmethod
    def limpiar_usuario(cls, value: str) -> str:
        value = value.strip().lower()
        if not 3 <= len(value) <= 30:
            raise ValueError("El usuario debe contener entre 3 y 30 caracteres")
        return value

    @field_validator("password")
    @classmethod
    def limitar_bytes_bcrypt(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("La contraseña no puede superar 72 bytes")
        return value


class LoginIn(BaseModel):
    usuario: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=1, max_length=72)

    @field_validator("usuario")
    @classmethod
    def normalizar_usuario(cls, value: str) -> str:
        return value.strip().lower()


class UsuarioOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    usuario: str
    rol: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
