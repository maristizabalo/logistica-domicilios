"""Endpoints para programacion semanal."""

from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.schedule_repository import ScheduleRepository
from app.schemas.common import MessageResponse
from app.schemas.weekly_schedule import (
    DuplicateWeekRequest,
    WeeklyScheduleCreate,
    WeeklyScheduleRead,
    WeeklyScheduleUpdate,
)
from app.services.exceptions import NotFoundError
from app.services.presenters import schedule_to_read
from app.services.schedule_service import ScheduleService


# router contiene las rutas HTTP de programacion.
router = APIRouter()


@router.get("", response_model=list[WeeklyScheduleRead])
def list_schedules(
    start_date: date | None = None,
    end_date: date | None = None,
    point_id: int | None = None,
    skip: int = 0,
    limit: int = 200,
    db: Session = Depends(get_db),
) -> list[WeeklyScheduleRead]:
    """Lista turnos programados con estado de cobertura."""

    # repository consulta turnos y relaciones.
    repository = ScheduleRepository(db)

    # schedules contiene los turnos encontrados.
    schedules = repository.list_filtered(start_date, end_date, point_id, skip, limit)
    return [schedule_to_read(schedule) for schedule in schedules]


@router.post("", response_model=WeeklyScheduleRead, status_code=201)
def create_schedule(payload: WeeklyScheduleCreate, db: Session = Depends(get_db)) -> WeeklyScheduleRead:
    """Crea un turno programado."""

    # service aplica reglas de negocio antes de guardar.
    service = ScheduleService(db)
    return schedule_to_read(service.create_schedule(payload))


@router.patch("/{schedule_id}", response_model=WeeklyScheduleRead)
def update_schedule(
    schedule_id: int,
    payload: WeeklyScheduleUpdate,
    db: Session = Depends(get_db),
) -> WeeklyScheduleRead:
    """Actualiza un turno programado."""

    # service valida y actualiza el turno.
    service = ScheduleService(db)
    return schedule_to_read(service.update_schedule(schedule_id, payload))


@router.delete("/{schedule_id}", response_model=MessageResponse)
def delete_schedule(schedule_id: int, db: Session = Depends(get_db)) -> MessageResponse:
    """Elimina un turno y sus asignaciones asociadas."""

    # repository administra eliminacion fisica de turnos.
    repository = ScheduleRepository(db)

    # schedule es el turno que se eliminara.
    schedule = repository.get(schedule_id)
    if not schedule:
        raise NotFoundError("El turno no existe.")
    repository.delete(schedule)
    return MessageResponse(message="Turno eliminado correctamente.")


@router.post("/duplicate-week", response_model=list[WeeklyScheduleRead], status_code=201)
def duplicate_week(payload: DuplicateWeekRequest, db: Session = Depends(get_db)) -> list[WeeklyScheduleRead]:
    """Duplica la programacion de una semana hacia otra."""

    # service crea los turnos destino sin copiar asignaciones.
    service = ScheduleService(db)

    # schedules contiene los nuevos turnos creados.
    schedules = service.duplicate_week(payload.source_week_start, payload.target_week_start, payload.template_name)
    return [schedule_to_read(schedule) for schedule in schedules]
