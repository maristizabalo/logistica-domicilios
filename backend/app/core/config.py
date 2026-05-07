"""Configuracion centralizada de la aplicacion.

Este modulo evita que las rutas o servicios lean variables de entorno
directamente, manteniendo la configuracion en un unico lugar.
"""

from dataclasses import dataclass
from functools import lru_cache
import os


@dataclass(frozen=True)
class Settings:
    """Valores configurables que necesita la API para iniciar."""

    # Nombre visible de la API en Swagger/OpenAPI.
    app_name: str

    # Prefijo comun para versionar todos los endpoints publicos.
    api_v1_prefix: str

    # Cadena de conexion usada por SQLAlchemy para abrir la base de datos.
    database_url: str

    # Origenes permitidos para que el frontend pueda consumir la API.
    cors_origins: list[str]


def _split_csv(value: str) -> list[str]:
    """Convierte una variable de entorno separada por comas en una lista limpia."""

    # parts contiene cada origen sin espacios en blanco alrededor.
    parts = [item.strip() for item in value.split(",")]
    return [item for item in parts if item]


@lru_cache
def get_settings() -> Settings:
    """Construye y memoriza la configuracion de la aplicacion."""

    # app_name permite cambiar el nombre sin tocar codigo.
    app_name = os.getenv("APP_NAME", "Ruben Dispatch API")

    # database_url cae en SQLite para que el MVP funcione inmediatamente.
    database_url = os.getenv("DATABASE_URL", "sqlite:///./ruben_dispatch.db")

    # cors_raw permite declarar varios frontends locales o de produccion.
    cors_raw = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    )

    return Settings(
        app_name=app_name,
        api_v1_prefix="/api/v1",
        database_url=database_url,
        cors_origins=_split_csv(cors_raw),
    )
