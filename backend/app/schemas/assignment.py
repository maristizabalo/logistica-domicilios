"""Esquemas de API para asignaciones."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.core.enums import AssignmentStatus


class AssignmentBase(BaseModel):
    """Campos compartidos de una asignacion."""

    # schedule_id identifica el turno que se va a cubrir.
    schedule_id: int = Field(gt=0)

    # pilot_id identifica el piloto asignado.
    pilot_id: int = Field(gt=0)

    # status indica el estado actual de la asignacion.
    status: AssignmentStatus = AssignmentStatus.ASSIGNED

    # notes guarda novedades o instrucciones.
    notes: str | None = None


class AssignmentCreate(AssignmentBase):
    """Datos necesarios para crear una asignacion."""


class AssignmentUpdate(BaseModel):
    """Datos opcionales para actualizar una asignacion."""

    # status cambia el estado operativo.
    status: AssignmentStatus | None = None

    # notes actualiza novedades o instrucciones.
    notes: str | None = None


class AssignmentRead(AssignmentBase):
    """Asignacion devuelta por la API."""

    model_config = ConfigDict(from_attributes=True)

    # id identifica la asignacion.
    id: int

    # created_at registra cuando se creo.
    created_at: datetime

    # updated_at registra la ultima modificacion.
    updated_at: datetime

    # pilot_name facilita pintar listas operativas.
    pilot_name: str | None = None

    # point_name facilita ver donde trabaja el piloto.
    point_name: str | None = None

    # client_name facilita ver para que cliente trabaja.
    client_name: str | None = None

    # service_date indica el dia del turno.
    service_date: str | None = None

    # schedule_time muestra el horario en texto corto.
    schedule_time: str | None = None


class AssignmentCoverage(BaseModel):
    """Estado de cobertura de un turno."""

    # schedule_id identifica el turno evaluado.
    schedule_id: int

    # point_name indica el punto del turno.
    point_name: str

    # client_name indica el cliente del punto.
    client_name: str

    # service_date indica la fecha del servicio.
    service_date: str

    # start_time indica la hora de inicio.
    start_time: str

    # end_time indica la hora fin.
    end_time: str

    # required_pilots indica cuantos pilotos se necesitan.
    required_pilots: int

    # assigned_pilots indica cuantos pilotos estan asignados.
    assigned_pilots: int

    # missing_pilots indica cuantos pilotos faltan.
    missing_pilots: int
