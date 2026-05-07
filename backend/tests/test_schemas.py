"""Pruebas basicas de validacion del backend."""

from datetime import date, time

import pytest
from pydantic import ValidationError

from app.schemas.weekly_schedule import WeeklyScheduleCreate


def test_schedule_rejects_invalid_time_range() -> None:
    """La programacion no acepta una hora fin anterior al inicio."""

    with pytest.raises(ValidationError):
        WeeklyScheduleCreate(
            point_id=1,
            service_date=date(2026, 5, 7),
            start_time=time(18, 0),
            end_time=time(8, 0),
            required_pilots=2,
        )


def test_schedule_accepts_valid_time_range() -> None:
    """La programacion acepta horarios ordenados."""

    # schedule representa un turno valido.
    schedule = WeeklyScheduleCreate(
        point_id=1,
        service_date=date(2026, 5, 7),
        start_time=time(8, 0),
        end_time=time(18, 0),
        required_pilots=2,
    )

    assert schedule.required_pilots == 2
