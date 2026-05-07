"""Esquemas de API para clientes."""

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import TimestampMixin


class ClientBase(BaseModel):
    """Campos compartidos al crear, actualizar y leer clientes."""

    # name guarda el nombre comercial del cliente.
    name: str = Field(min_length=2, max_length=120)

    # contact_name guarda la persona responsable del cliente.
    contact_name: str = Field(min_length=2, max_length=120)

    # phone guarda el numero de contacto principal.
    phone: str = Field(min_length=5, max_length=40)

    # notes conserva observaciones operativas.
    notes: str | None = None

    # is_active indica si el cliente sigue disponible para operacion.
    is_active: bool = True


class ClientCreate(ClientBase):
    """Datos necesarios para registrar un cliente."""


class ClientUpdate(BaseModel):
    """Datos opcionales para modificar un cliente existente."""

    # name actualiza el nombre comercial cuando se envia.
    name: str | None = Field(default=None, min_length=2, max_length=120)

    # contact_name actualiza el contacto cuando se envia.
    contact_name: str | None = Field(default=None, min_length=2, max_length=120)

    # phone actualiza el telefono cuando se envia.
    phone: str | None = Field(default=None, min_length=5, max_length=40)

    # notes actualiza las observaciones cuando se envia.
    notes: str | None = None

    # is_active activa o desactiva el cliente.
    is_active: bool | None = None


class ClientRead(ClientBase, TimestampMixin):
    """Cliente devuelto por la API."""

    model_config = ConfigDict(from_attributes=True)

    # id identifica el cliente en base de datos.
    id: int
