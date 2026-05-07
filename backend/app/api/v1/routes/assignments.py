"""Endpoints para asignaciones de pilotos."""

from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.assignment_repository import AssignmentRepository
from app.repositories.schedule_repository import ScheduleRepository
from app.schemas.assignment import AssignmentCoverage, AssignmentCreate, AssignmentRead, AssignmentUpdate
from app.schemas.common import MessageResponse
from app.services.assignment_service import AssignmentService
from app.services.exceptions import NotFoundError
from app.services.presenters import assignment_to_read, schedule_to_coverage


# router contiene las rutas HTTP de asignaciones.
router = APIRouter()


@router.get("", response_model=list[AssignmentRead])
def list_assignments(
    start_date: date | None = None,
    end_date: date | None = None,
    pilot_id: int | None = None,
    schedule_id: int | None = None,
    db: Session = Depends(get_db),
) -> list[AssignmentRead]:
    """Lista asignaciones con detalle operativo."""

    # repository consulta asignaciones enriquecidas.
    repository = AssignmentRepository(db)

    # assignments contiene los registros encontrados.
    assignments = repository.list_detailed(start_date, end_date, pilot_id, schedule_id)
    return [assignment_to_read(assignment) for assignment in assignments]


@router.post("", response_model=AssignmentRead, status_code=201)
def create_assignment(payload: AssignmentCreate, db: Session = Depends(get_db)) -> AssignmentRead:
    """Asigna un piloto a un turno."""

    # service valida disponibilidad, cupos y cruces horarios.
    service = AssignmentService(db)
    return assignment_to_read(service.create_assignment(payload))


@router.patch("/{assignment_id}", response_model=AssignmentRead)
def update_assignment(
    assignment_id: int,
    payload: AssignmentUpdate,
    db: Session = Depends(get_db),
) -> AssignmentRead:
    """Actualiza estado o notas de una asignacion."""

    # service centraliza la actualizacion.
    service = AssignmentService(db)
    return assignment_to_read(service.update_assignment(assignment_id, payload))


@router.delete("/{assignment_id}", response_model=MessageResponse)
def delete_assignment(assignment_id: int, db: Session = Depends(get_db)) -> MessageResponse:
    """Libera un piloto de un turno eliminando la asignacion."""

    # service valida existencia y elimina.
    service = AssignmentService(db)
    service.delete_assignment(assignment_id)
    return MessageResponse(message="Asignacion eliminada correctamente.")


@router.get("/coverage", response_model=list[AssignmentCoverage])
def get_coverage(
    start_date: date | None = None,
    end_date: date | None = None,
    db: Session = Depends(get_db),
) -> list[AssignmentCoverage]:
    """Devuelve cobertura de turnos para detectar faltantes."""

    # repository consulta turnos del rango.
    repository = ScheduleRepository(db)

    # schedules contiene los turnos a evaluar.
    schedules = repository.list_filtered(start_date, end_date, limit=500)
    if not schedules:
        raise NotFoundError("No hay turnos para el rango consultado.")
    return [schedule_to_coverage(schedule) for schedule in schedules]
