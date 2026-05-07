"""Repositorio de programacion semanal."""

from datetime import date

from sqlalchemy.orm import Session, joinedload

from app.models.operation_point import OperationPoint
from app.models.weekly_schedule import WeeklySchedule
from app.repositories.base import BaseRepository


class ScheduleRepository(BaseRepository[WeeklySchedule]):
    """Consultas especificas para turnos programados."""

    def __init__(self, db: Session) -> None:
        """Inicializa el repositorio con el modelo WeeklySchedule."""

        super().__init__(db, WeeklySchedule)

    def list_filtered(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
        point_id: int | None = None,
        skip: int = 0,
        limit: int = 200,
    ) -> list[WeeklySchedule]:
        """Lista turnos con filtros de fecha y punto."""

        # query incluye punto y cliente para evitar consultas repetidas.
        query = self.db.query(WeeklySchedule).options(
            joinedload(WeeklySchedule.point).joinedload(OperationPoint.client),
            joinedload(WeeklySchedule.assignments),
        )
        if start_date:
            query = query.filter(WeeklySchedule.service_date >= start_date)
        if end_date:
            query = query.filter(WeeklySchedule.service_date <= end_date)
        if point_id:
            query = query.filter(WeeklySchedule.point_id == point_id)
        return (
            query.order_by(WeeklySchedule.service_date, WeeklySchedule.start_time)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def list_by_template(self, template_name: str) -> list[WeeklySchedule]:
        """Busca turnos guardados bajo una plantilla semanal."""

        return (
            self.db.query(WeeklySchedule)
            .filter(WeeklySchedule.template_name == template_name)
            .order_by(WeeklySchedule.service_date, WeeklySchedule.start_time)
            .all()
        )
