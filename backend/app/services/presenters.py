"""Funciones que convierten modelos ORM en respuestas de API enriquecidas."""

from app.models.assignment import Assignment
from app.models.operation_point import OperationPoint
from app.models.weekly_schedule import WeeklySchedule
from app.schemas.assignment import AssignmentCoverage, AssignmentRead
from app.schemas.operation_point import OperationPointRead
from app.schemas.weekly_schedule import WeeklyScheduleRead


def point_to_read(point: OperationPoint) -> OperationPointRead:
    """Agrega el nombre del cliente al punto antes de devolverlo."""

    # client_name evita una llamada extra desde el frontend.
    client_name = point.client.name if point.client else None
    return OperationPointRead.model_validate(point).model_copy(update={"client_name": client_name})


def schedule_to_read(schedule: WeeklySchedule) -> WeeklyScheduleRead:
    """Agrega cobertura, punto y cliente a un turno programado."""

    # assigned_pilots cuenta asignaciones activas asociadas al turno.
    assigned_pilots = len([assignment for assignment in schedule.assignments if assignment.status != "cancelled"])

    # missing_pilots muestra la brecha de cobertura del turno.
    missing_pilots = max(schedule.required_pilots - assigned_pilots, 0)

    # point_name expone el nombre del punto si la relacion esta cargada.
    point_name = schedule.point.name if schedule.point else None

    # client_name expone el nombre del cliente si la relacion esta cargada.
    client_name = schedule.point.client.name if schedule.point and schedule.point.client else None

    return WeeklyScheduleRead.model_validate(schedule).model_copy(
        update={
            "assigned_pilots": assigned_pilots,
            "missing_pilots": missing_pilots,
            "point_name": point_name,
            "client_name": client_name,
        }
    )


def assignment_to_read(assignment: Assignment) -> AssignmentRead:
    """Agrega datos del piloto, cliente, punto y horario a una asignacion."""

    # schedule representa el turno asignado.
    schedule = assignment.schedule

    # pilot_name evita resolver el piloto en el frontend.
    pilot_name = assignment.pilot.full_name if assignment.pilot else None

    # point_name muestra el punto donde se presta el servicio.
    point_name = schedule.point.name if schedule and schedule.point else None

    # client_name muestra el cliente final del punto.
    client_name = schedule.point.client.name if schedule and schedule.point and schedule.point.client else None

    # service_date serializa la fecha para vistas y reportes.
    service_date = schedule.service_date.isoformat() if schedule else None

    # schedule_time resume el rango horario.
    schedule_time = f"{schedule.start_time:%H:%M} - {schedule.end_time:%H:%M}" if schedule else None

    return AssignmentRead.model_validate(assignment).model_copy(
        update={
            "pilot_name": pilot_name,
            "point_name": point_name,
            "client_name": client_name,
            "service_date": service_date,
            "schedule_time": schedule_time,
        }
    )


def schedule_to_coverage(schedule: WeeklySchedule) -> AssignmentCoverage:
    """Convierte un turno en una fila de cobertura operacional."""

    # assigned_pilots cuenta los pilotos no cancelados.
    assigned_pilots = len([assignment for assignment in schedule.assignments if assignment.status != "cancelled"])

    # missing_pilots representa el faltante operativo.
    missing_pilots = max(schedule.required_pilots - assigned_pilots, 0)

    return AssignmentCoverage(
        schedule_id=schedule.id,
        point_name=schedule.point.name if schedule.point else "Sin punto",
        client_name=schedule.point.client.name if schedule.point and schedule.point.client else "Sin cliente",
        service_date=schedule.service_date.isoformat(),
        start_time=f"{schedule.start_time:%H:%M}",
        end_time=f"{schedule.end_time:%H:%M}",
        required_pilots=schedule.required_pilots,
        assigned_pilots=assigned_pilots,
        missing_pilots=missing_pilots,
    )
