"""Esquemas de API para puntos de operacion."""

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import TimestampMixin


class OperationPointBase(BaseModel):
    """Campos compartidos de un punto de operacion."""

    # client_id relaciona el punto con su cliente.
    client_id: int = Field(gt=0)

    # name guarda el nombre del punto.
    name: str = Field(min_length=2, max_length=120)

    # address guarda la direccion fisica.
    address: str = Field(min_length=4, max_length=180)

    # notes conserva instrucciones del punto.
    notes: str | None = None

    # is_active indica si el punto se puede programar.
    is_active: bool = True


class OperationPointCreate(OperationPointBase):
    """Datos necesarios para crear un punto."""


class OperationPointUpdate(BaseModel):
    """Datos opcionales para actualizar un punto."""

    # client_id permite mover el punto a otro cliente si cambia la operacion.
    client_id: int | None = Field(default=None, gt=0)

    # name actualiza el nombre del punto.
    name: str | None = Field(default=None, min_length=2, max_length=120)

    # address actualiza la direccion del punto.
    address: str | None = Field(default=None, min_length=4, max_length=180)

    # notes actualiza las observaciones.
    notes: str | None = None

    # is_active activa o desactiva el punto.
    is_active: bool | None = None


class OperationPointRead(OperationPointBase, TimestampMixin):
    """Punto de operacion devuelto por la API."""

    model_config = ConfigDict(from_attributes=True)

    # id identifica el punto de operacion.
    id: int

    # client_name facilita pintar listados sin otra llamada al backend.
    client_name: str | None = None
