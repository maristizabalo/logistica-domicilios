"""Esquemas de API para el panel principal."""

from pydantic import BaseModel

from app.schemas.assignment import AssignmentCoverage


class DashboardAlert(BaseModel):
    """Alerta operacional calculada por el backend."""

    # type clasifica la alerta para pintarla con color.
    type: str

    # message explica el problema o aviso.
    message: str


class DashboardSummary(BaseModel):
    """Resumen principal que consume el dashboard."""

    # active_services_today cuenta turnos programados para hoy.
    active_services_today: int

    # available_pilots cuenta pilotos activos.
    available_pilots: int

    # pending_shifts cuenta turnos de la semana con pilotos faltantes.
    pending_shifts: int

    # uncovered_points cuenta turnos sin ningun piloto asignado.
    uncovered_points: int

    # weekly_required_pilots suma la demanda semanal de pilotos.
    weekly_required_pilots: int

    # weekly_assigned_pilots suma asignaciones de la semana.
    weekly_assigned_pilots: int

    # alerts lista novedades calculadas por automatizaciones.
    alerts: list[DashboardAlert]

    # coverage lista el estado de cobertura de los turnos proximos.
    coverage: list[AssignmentCoverage]
