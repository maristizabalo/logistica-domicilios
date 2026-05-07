"""Esquemas de API para programacion semanal."""

from datetime import date, time

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.schemas.common import TimestampMixin


class WeeklyScheduleBase(BaseModel):
    """Campos compartidos por los turnos programados."""

    # point_id relaciona el turno con un punto de operacion.
    point_id: int = Field(gt=0)

    # service_date define el dia exacto del servicio.
    service_date: date

    # start_time define la hora de inicio.
    start_time: time

    # end_time define la hora de finalizacion.
    end_time: time

    # required_pilots define cuantos pilotos necesita el turno.
    required_pilots: int = Field(ge=1, le=200)

    # template_name etiqueta programaciones reutilizables.
    template_name: str | None = Field(default=None, max_length=120)

    # notes guarda instrucciones especificas del turno.
    notes: str | None = None

    @field_validator("end_time")
    @classmethod
    def validate_time_range(cls, end_time: time, info) -> time:
        """Evita horarios cerrados antes o exactamente al inicio."""

        # start_time es la hora de inicio recibida en el payload.
        start_time = info.data.get("start_time")
        if start_time and end_time <= start_time:
            raise ValueError("La hora fin debe ser posterior a la hora inicio.")
        return end_time


class WeeklyScheduleCreate(WeeklyScheduleBase):
    """Datos necesarios para crear un turno."""


class WeeklyScheduleUpdate(BaseModel):
    """Datos opcionales para actualizar un turno."""

    # point_id cambia el punto asociado al turno.
    point_id: int | None = Field(default=None, gt=0)

    # service_date cambia el dia del servicio.
    service_date: date | None = None

    # start_time cambia la hora de inicio.
    start_time: time | None = None

    # end_time cambia la hora de fin.
    end_time: time | None = None

    # required_pilots cambia la cantidad requerida.
    required_pilots: int | None = Field(default=None, ge=1, le=200)

    # template_name actualiza la etiqueta reusable.
    template_name: str | None = Field(default=None, max_length=120)

    # notes actualiza instrucciones del turno.
    notes: str | None = None


class WeeklyScheduleRead(WeeklyScheduleBase, TimestampMixin):
    """Turno programado devuelto por la API."""

    model_config = ConfigDict(from_attributes=True)

    # id identifica el turno programado.
    id: int

    # point_name facilita visualizar la programacion.
    point_name: str | None = None

    # client_name facilita filtrar por cliente en el frontend.
    client_name: str | None = None

    # assigned_pilots indica cuantos pilotos ya estan asignados.
    assigned_pilots: int = 0

    # missing_pilots indica cuantos pilotos faltan por cubrir.
    missing_pilots: int = 0


class DuplicateWeekRequest(BaseModel):
    """Solicitud para duplicar una semana de programacion."""

    # source_week_start indica la fecha inicial de la semana origen.
    source_week_start: date

    # target_week_start indica la fecha inicial de la semana destino.
    target_week_start: date

    # template_name etiqueta los turnos duplicados para reutilizacion futura.
    template_name: str | None = Field(default=None, max_length=120)
