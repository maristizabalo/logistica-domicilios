"""Esquemas de API para pilotos."""

from pydantic import BaseModel, ConfigDict, Field

from app.core.enums import VehicleType
from app.schemas.common import TimestampMixin


class PilotBase(BaseModel):
    """Campos compartidos para pilotos."""

    # full_name guarda el nombre completo del piloto.
    full_name: str = Field(min_length=3, max_length=140)

    # phone guarda el telefono principal.
    phone: str = Field(min_length=5, max_length=40)

    # document_number guarda el documento del piloto.
    document_number: str = Field(min_length=4, max_length=60)

    # vehicle_type clasifica el vehiculo usado por el piloto.
    vehicle_type: VehicleType = VehicleType.MOTORCYCLE

    # vehicle_plate guarda la placa si aplica.
    vehicle_plate: str | None = Field(default=None, max_length=30)

    # availability describe disponibilidad y restricciones.
    availability: str = Field(default="Disponible", max_length=180)

    # neighborhood guarda el barrio o zona base.
    neighborhood: str | None = Field(default=None, max_length=100)

    # eps registra la EPS del piloto.
    eps: str | None = Field(default=None, max_length=100)

    # arl registra la ARL del piloto.
    arl: str | None = Field(default=None, max_length=100)

    # experience_years guarda anos aproximados de experiencia.
    experience_years: int = Field(default=0, ge=0, le=60)

    # photo_url permite mostrar foto externa.
    photo_url: str | None = Field(default=None, max_length=250)

    # notes conserva observaciones internas.
    notes: str | None = None

    # is_active indica si el piloto puede asignarse.
    is_active: bool = True


class PilotCreate(PilotBase):
    """Datos necesarios para crear un piloto."""


class PilotUpdate(BaseModel):
    """Datos opcionales para modificar un piloto."""

    # full_name actualiza el nombre cuando se envia.
    full_name: str | None = Field(default=None, min_length=3, max_length=140)

    # phone actualiza el telefono cuando se envia.
    phone: str | None = Field(default=None, min_length=5, max_length=40)

    # document_number actualiza el documento cuando se envia.
    document_number: str | None = Field(default=None, min_length=4, max_length=60)

    # vehicle_type actualiza el tipo de vehiculo.
    vehicle_type: VehicleType | None = None

    # vehicle_plate actualiza la placa del vehiculo.
    vehicle_plate: str | None = Field(default=None, max_length=30)

    # availability actualiza disponibilidad.
    availability: str | None = Field(default=None, max_length=180)

    # neighborhood actualiza el barrio base.
    neighborhood: str | None = Field(default=None, max_length=100)

    # eps actualiza la EPS.
    eps: str | None = Field(default=None, max_length=100)

    # arl actualiza la ARL.
    arl: str | None = Field(default=None, max_length=100)

    # experience_years actualiza la experiencia.
    experience_years: int | None = Field(default=None, ge=0, le=60)

    # photo_url actualiza la URL de foto.
    photo_url: str | None = Field(default=None, max_length=250)

    # notes actualiza observaciones.
    notes: str | None = None

    # is_active activa o desactiva el piloto.
    is_active: bool | None = None


class PilotRead(PilotBase, TimestampMixin):
    """Piloto devuelto por la API."""

    model_config = ConfigDict(from_attributes=True)

    # id identifica el piloto.
    id: int
