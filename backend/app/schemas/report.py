"""Esquemas de API para reportes."""

from pydantic import BaseModel


class WeeklyReportRow(BaseModel):
    """Fila resumida del reporte semanal."""

    # client_name indica el cliente atendido.
    client_name: str

    # point_name indica el punto de operacion.
    point_name: str

    # service_date indica la fecha del servicio.
    service_date: str

    # start_time indica hora de inicio.
    start_time: str

    # end_time indica hora de finalizacion.
    end_time: str

    # required_pilots indica pilotos solicitados.
    required_pilots: int

    # assigned_pilots indica pilotos asignados.
    assigned_pilots: int

    # missing_pilots indica pilotos faltantes.
    missing_pilots: int

    # worked_hours estima horas programadas multiplicadas por pilotos asignados.
    worked_hours: float


class WeeklyReport(BaseModel):
    """Reporte semanal completo."""

    # week_start indica el lunes o fecha inicial consultada.
    week_start: str

    # week_end indica el final del rango semanal.
    week_end: str

    # rows contiene el detalle por turno.
    rows: list[WeeklyReportRow]
