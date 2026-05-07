"""Reglas de negocio para programacion semanal."""

from datetime import date, timedelta

from sqlalchemy.orm import Session

from app.models.weekly_schedule import WeeklySchedule
from app.repositories.point_repository import PointRepository
from app.repositories.schedule_repository import ScheduleRepository
from app.schemas.weekly_schedule import WeeklyScheduleCreate, WeeklyScheduleUpdate
from app.services.exceptions import BusinessRuleError, NotFoundError


class ScheduleService:
    """Coordina validaciones y reutilizacion de turnos semanales."""

    def __init__(self, db: Session) -> None:
        """Recibe la sesion y prepara repositorios."""

        # schedule_repository administra turnos programados.
        self.schedule_repository = ScheduleRepository(db)

        # point_repository valida que los puntos existan y esten activos.
        self.point_repository = PointRepository(db)

    def create_schedule(self, payload: WeeklyScheduleCreate) -> WeeklySchedule:
        """Crea un turno validando el punto asociado."""

        # point es el punto donde se prestara el servicio.
        point = self.point_repository.get(payload.point_id)
        if not point:
            raise NotFoundError("El punto seleccionado no existe.")
        if not point.is_active:
            raise BusinessRuleError("No puedes programar un punto inactivo.")
        return self.schedule_repository.create(payload)

    def update_schedule(self, schedule_id: int, payload: WeeklyScheduleUpdate) -> WeeklySchedule:
        """Actualiza un turno existente con validaciones basicas."""

        # schedule es el turno que se va a modificar.
        schedule = self.schedule_repository.get(schedule_id)
        if not schedule:
            raise NotFoundError("El turno no existe.")

        # data contiene solo los campos enviados por el cliente.
        data = payload.model_dump(exclude_unset=True)

        # next_start representa la hora de inicio resultante.
        next_start = data.get("start_time", schedule.start_time)

        # next_end representa la hora de fin resultante.
        next_end = data.get("end_time", schedule.end_time)
        if next_end <= next_start:
            raise BusinessRuleError("La hora fin debe ser posterior a la hora inicio.")

        # next_point_id permite validar un cambio de punto.
        next_point_id = data.get("point_id")
        if next_point_id:
            point = self.point_repository.get(next_point_id)
            if not point:
                raise NotFoundError("El punto seleccionado no existe.")
            if not point.is_active:
                raise BusinessRuleError("No puedes programar un punto inactivo.")

        return self.schedule_repository.update(schedule, payload)

    def duplicate_week(
        self,
        source_week_start: date,
        target_week_start: date,
        template_name: str | None = None,
    ) -> list[WeeklySchedule]:
        """Duplica turnos de una semana hacia otra sin copiar asignaciones."""

        # source_week_end cierra el rango de siete dias a copiar.
        source_week_end = source_week_start + timedelta(days=6)

        # source_schedules contiene los turnos base que se reutilizaran.
        source_schedules = self.schedule_repository.list_filtered(source_week_start, source_week_end, limit=500)
        if not source_schedules:
            raise BusinessRuleError("No hay turnos en la semana origen para duplicar.")

        # created_schedules acumula los turnos creados para responder al frontend.
        created_schedules: list[WeeklySchedule] = []
        for schedule in source_schedules:
            # day_offset conserva el mismo dia relativo dentro de la semana.
            day_offset = (schedule.service_date - source_week_start).days

            # payload contiene el nuevo turno sin pilotos asignados.
            payload = WeeklyScheduleCreate(
                point_id=schedule.point_id,
                service_date=target_week_start + timedelta(days=day_offset),
                start_time=schedule.start_time,
                end_time=schedule.end_time,
                required_pilots=schedule.required_pilots,
                template_name=template_name or schedule.template_name,
                notes=schedule.notes,
            )
            created_schedules.append(self.schedule_repository.create(payload))
        return created_schedules
