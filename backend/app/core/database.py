"""Conexion y sesion de base de datos.

La aplicacion usa SQLAlchemy como ORM para poder cambiar de SQLite a
PostgreSQL sin reescribir la logica de negocio.
"""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings


class Base(DeclarativeBase):
    """Clase base que comparten todos los modelos ORM."""


# settings contiene la configuracion global leida desde variables de entorno.
settings = get_settings()

# connect_args ajusta SQLite para permitir uso desde FastAPI durante desarrollo.
connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}

# engine administra el pool de conexiones hacia la base de datos.
engine = create_engine(settings.database_url, connect_args=connect_args)

# SessionLocal fabrica sesiones independientes por request.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Entrega una sesion de base de datos y la cierra al terminar el request."""

    # db representa la unidad de trabajo para una peticion HTTP.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Crea las tablas del MVP cuando la aplicacion arranca."""

    # Importar modelos registra sus tablas en Base.metadata.
    from app import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
