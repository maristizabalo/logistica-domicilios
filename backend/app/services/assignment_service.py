"""Reglas de negocio para asignar pilotos a turnos."""

from sqlalchemy.orm import Session

from app.models.assignment import Assignment
from app.repositories.assignment_repository import AssignmentRepository
from app.repositories.pilot_repository import PilotRepository
from app.repositories.schedule_repository import ScheduleRepository
from app.schemas.assignment import AssignmentCreate, AssignmentUpdate
from app.services.exceptions import BusinessRuleError, NotFoundError


class AssignmentService:
    """Coordina validaciones antes de crear o actualizar asignaciones."""

    def __init__(self, db: Session) -> None:
        """Recibe la sesion y prepara repositorios necesarios."""

        # assignment_repository administra persistencia de asignaciones.
        self.assignment_repository = AssignmentRepository(db)

        # schedule_repository permite consultar el turno objetivo.
        self.schedule_repository = ScheduleRepository(db)

        # pilot_repository permite validar estado y existencia del piloto.
        self.pilot_repository = PilotRepository(db)

    def create_assignment(self, payload: AssignmentCreate) -> Assignment:
        """Crea una asignacion evitando duplicados, sobrecupos y cruces."""

        # schedule es el turno al que se asignara el piloto.
        schedule = self.schedule_repository.get(payload.schedule_id)
        if not schedule:
            raise NotFoundError("El turno seleccionado no existe.")

        # pilot es el domiciliario que se quiere asignar.
        pilot = self.pilot_repository.get(payload.pilot_id)
        if not pilot:
            raise NotFoundError("El piloto seleccionado no existe.")
        if not pilot.is_active:
            raise BusinessRuleError("No puedes asignar un piloto inactivo.")

        # existing evita asignar dos veces el mismo piloto al mismo turno.
        existing = self.assignment_repository.find_existing(payload.schedule_id, payload.pilot_id)
        if existing:
            raise BusinessRuleError("Este piloto ya esta asignado a ese turno.")

        # assigned_count impide exceder la cantidad de pilotos requerida.
        assigned_count = self.assignment_repository.count_active_by_schedule(payload.schedule_id)
        if assigned_count >= schedule.required_pilots:
            raise BusinessRuleError("El turno ya tiene todos los pilotos requeridos.")

        # overlap detecta horarios cruzados del mismo piloto en la misma fecha.
        overlap = self.assignment_repository.find_overlap(
            pilot_id=payload.pilot_id,
            service_date=schedule.service_date,
            start_time=schedule.start_time,
            end_time=schedule.end_time,
        )
        if overlap:
            raise BusinessRuleError("El piloto ya tiene una asignacion cruzada en ese horario.")

        return self.assignment_repository.create(payload)

    def update_assignment(self, assignment_id: int, payload: AssignmentUpdate) -> Assignment:
        """Actualiza el estado o notas de una asignacion existente."""

        # assignment es el registro que se va a modificar.
        assignment = self.assignment_repository.get(assignment_id)
        if not assignment:
            raise NotFoundError("La asignacion no existe.")
        return self.assignment_repository.update(assignment, payload)

    def delete_assignment(self, assignment_id: int) -> None:
        """Elimina una asignacion cuando se requiere liberar el cupo."""

        # assignment es el registro que se va a eliminar.
        assignment = self.assignment_repository.get(assignment_id)
        if not assignment:
            raise NotFoundError("La asignacion no existe.")
        self.assignment_repository.delete(assignment)
