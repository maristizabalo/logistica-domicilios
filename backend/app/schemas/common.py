"""Esquemas comunes reutilizados por varios modulos."""

from datetime import datetime

from pydantic import BaseModel, Field


class MessageResponse(BaseModel):
    """Respuesta simple para acciones que no devuelven una entidad completa."""

    # message describe el resultado de la operacion.
    message: str


class TimestampMixin(BaseModel):
    """Campos de auditoria devueltos por entidades persistidas."""

    # created_at indica cuando se creo el registro.
    created_at: datetime

    # updated_at indica cuando se modifico por ultima vez el registro.
    updated_at: datetime


class PaginationParams(BaseModel):
    """Parametros de paginacion basicos para listados."""

    # skip define cuantos registros saltar desde el inicio.
    skip: int = Field(default=0, ge=0)

    # limit define cuantos registros devolver como maximo.
    limit: int = Field(default=100, ge=1, le=500)
