"""Registro central de modelos ORM."""

from app.models.assignment import Assignment
from app.models.client import Client
from app.models.observation import Observation
from app.models.operation_point import OperationPoint
from app.models.pilot import Pilot
from app.models.weekly_schedule import WeeklySchedule

__all__ = [
    "Assignment",
    "Client",
    "Observation",
    "OperationPoint",
    "Pilot",
    "WeeklySchedule",
]
