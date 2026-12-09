from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Configuracion(BaseSettings):
    """Configuración desde variables de entorno (.env) con valores por defecto seguros."""

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    DATABASE_URL: str = "sqlite:///proyecto.db"
    SECRET_KEY: str = "clave-secreta-de-desarrollo-cambiar-en-produccion-0123456789"
    ENTORNO: str = "dev"
    ALGORITMO_JWT: str = "HS256"
    EXPIRA_MINUTOS: int = 60
    CORS_ORIGINS: str = "http://localhost:5173,http://127.0.0.1:5500"
    SEED_ADMIN_USERNAME: str = "admin"
    SEED_ADMIN_PASSWORD: str = ""

    @property
    def origenes_cors(self) -> list[str]:
        """Lista blanca de orígenes permitidos (nunca '*')."""
        return [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]


@lru_cache
def obtener_config() -> Configuracion:
    return Configuracion()
