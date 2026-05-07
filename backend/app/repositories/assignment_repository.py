"""Repositorio de asignaciones."""

from datetime import date, time

from sqlalchemy.orm import Session, joinedload

from app.core.enums import AssignmentStatus
from app.models.assignment import Assignment
from app.models.operation_point import OperationPoint
from app.models.weekly_schedule import WeeklySchedule
from app.repositories.base import BaseRepository


class AssignmentRepository(BaseRepository[Assignment]):
    """Consultas especificas para asignaciones de pilotos."""

    def __init__(self, db: Session) -> None:
        """Inicializa el repositorio con el modelo Assignment."""

        super().__init__(db, Assignment)

    def list_detailed(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
        pilot_id: int | None = None,
        schedule_id: int | None = None,
    ) -> list[Assignment]:
        """Lista asignaciones incluyendo piloto, turno, punto y cliente."""

        # query precarga relaciones necesarias para la respuesta del frontend.
        query = self.db.query(Assignment).options(
            joinedload(Assignment.pilot),
            joinedload(Assignment.schedule).joinedload(WeeklySchedule.point).joinedload(OperationPoint.client),
        )
        if pilot_id:
            query = query.filter(Assignment.pilot_id == pilot_id)
        if schedule_id:
            query = query.filter(Assignment.schedule_id == schedule_id)
        if start_date or end_date:
            query = query.join(Assignment.schedule)
        if start_date:
            query = query.filter(WeeklySchedule.service_date >= start_date)
        if end_date:
            query = query.filter(WeeklySchedule.service_date <= end_date)
        return query.order_by(Assignment.created_at.desc()).all()

    def count_active_by_schedule(self, schedule_id: int) -> int:
        """Cuenta asignaciones no canceladas de un turno."""

        return (
            self.db.query(Assignment)
            .filter(
                Assignment.schedule_id == schedule_id,
                Assignment.status != AssignmentStatus.CANCELLED.value,
            )
            .count()
        )

    def find_existing(self, schedule_id: int, pilot_id: int) -> Assignment | None:
        """Busca si el piloto ya esta en el mismo turno."""

        return (
            self.db.query(Assignment)
            .filter(Assignment.schedule_id == schedule_id, Assignment.pilot_id == pilot_id)
            .first()
        )

    def find_overlap(
        self,
        pilot_id: int,
        service_date: date,
        start_time: time,
        end_time: time,
        ignore_assignment_id: int | None = None,
    ) -> Assignment | None:
        """Detecta si un piloto ya tiene otra asignacion cruzada."""

        # query busca asignaciones del mismo piloto en la misma fecha con cruce horario.
        query = (
            self.db.query(Assignment)
            .join(Assignment.schedule)
            .filter(
                Assignment.pilot_id == pilot_id,
                Assignment.status != AssignmentStatus.CANCELLED.value,
                WeeklySchedule.service_date == service_date,
                WeeklySchedule.start_time < end_time,
                WeeklySchedule.end_time > start_time,
            )
        )
        if ignore_assignment_id:
            query = query.filter(Assignment.id != ignore_assignment_id)
        return query.first()
