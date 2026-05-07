"""Servicio que calcula indicadores del panel principal."""

from datetime import date, timedelta

from sqlalchemy.orm import Session

from app.repositories.pilot_repository import PilotRepository
from app.repositories.schedule_repository import ScheduleRepository
from app.schemas.dashboard import DashboardAlert, DashboardSummary
from app.services.presenters import schedule_to_coverage


class DashboardService:
    """Calcula metricas operativas sin ensuciar las rutas HTTP."""

    def __init__(self, db: Session) -> None:
        """Recibe la sesion y prepara repositorios."""

        # schedule_repository consulta turnos para calcular cobertura.
        self.schedule_repository = ScheduleRepository(db)

        # pilot_repository consulta pilotos activos.
        self.pilot_repository = PilotRepository(db)

    def get_summary(self, today: date | None = None) -> DashboardSummary:
        """Construye el resumen del dashboard para la fecha actual."""

        # current_day permite probar el servicio con fechas controladas.
        current_day = today or date.today()

        # week_start toma el lunes de la semana actual.
        week_start = current_day - timedelta(days=current_day.weekday())

        # week_end cierra el rango semanal.
        week_end = week_start + timedelta(days=6)

        # today_schedules contiene los servicios del dia.
        today_schedules = self.schedule_repository.list_filtered(current_day, current_day, limit=500)

        # week_schedules contiene todos los turnos de la semana.
        week_schedules = self.schedule_repository.list_filtered(week_start, week_end, limit=500)

        # active_pilots contiene pilotos disponibles para operar.
        active_pilots = self.pilot_repository.list_filtered(active_only=True, limit=1000)

        # coverage_rows convierte cada turno en estado de cobertura.
        coverage_rows = [schedule_to_coverage(schedule) for schedule in week_schedules]

        # pending_rows filtra turnos con faltantes.
        pending_rows = [row for row in coverage_rows if row.missing_pilots > 0]

        # uncovered_rows filtra turnos sin ningun piloto asignado.
        uncovered_rows = [row for row in coverage_rows if row.assigned_pilots == 0]

        # alerts se llena con avisos importantes para operacion.
        alerts: list[DashboardAlert] = []
        for row in pending_rows[:8]:
            alerts.append(
                DashboardAlert(
                    type="coverage",
                    message=f"{row.point_name} tiene {row.missing_pilots} piloto(s) faltante(s) el {row.service_date}.",
                )
            )

        return DashboardSummary(
            active_services_today=len(today_schedules),
            available_pilots=len(active_pilots),
            pending_shifts=len(pending_rows),
            uncovered_points=len(uncovered_rows),
            weekly_required_pilots=sum(row.required_pilots for row in coverage_rows),
            weekly_assigned_pilots=sum(row.assigned_pilots for row in coverage_rows),
            alerts=alerts,
            coverage=coverage_rows[:30],
        )
