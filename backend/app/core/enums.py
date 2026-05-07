"""Enumeraciones compartidas por modelos, esquemas y reglas de negocio."""

from enum import StrEnum


class ActiveStatus(StrEnum):
    """Estados comunes para entidades que pueden activarse o desactivarse."""

    ACTIVE = "active"
    INACTIVE = "inactive"


class VehicleType(StrEnum):
    """Tipos de vehiculo que puede usar un piloto domiciliario."""

    MOTORCYCLE = "motorcycle"
    BICYCLE = "bicycle"
    CAR = "car"
    WALKER = "walker"
    OTHER = "other"


class AssignmentStatus(StrEnum):
    """Estados del ciclo operativo de una asignacion."""

    ASSIGNED = "assigned"
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class ObservationEntity(StrEnum):
    """Tipos de entidad que pueden recibir observaciones."""

    CLIENT = "client"
    POINT = "point"
    PILOT = "pilot"
    SCHEDULE = "schedule"
    ASSIGNMENT = "assignment"
