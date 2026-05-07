"""Modelo ORM para asignaciones de pilotos."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.core.enums import AssignmentStatus


class Assignment(Base):
    """Relaciona un piloto con un turno programado."""

    __tablename__ = "assignments"
    __table_args__ = (
        UniqueConstraint("schedule_id", "pilot_id", name="uq_schedule_pilot"),
    )

    # id identifica de forma unica la asignacion.
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # schedule_id conecta la asignacion con un turno.
    schedule_id: Mapped[int] = mapped_column(ForeignKey("weekly_schedules.id"), index=True)

    # pilot_id conecta la asignacion con un piloto.
    pilot_id: Mapped[int] = mapped_column(ForeignKey("pilots.id"), index=True)

    # status representa el estado operativo actual.
    status: Mapped[str] = mapped_column(String(40), default=AssignmentStatus.ASSIGNED.value, index=True)

    # notes conserva instrucciones o novedades de la asignacion.
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    # created_at registra cuando se creo la asignacion.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # updated_at registra la ultima modificacion de la asignacion.
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # schedule expone el turno asignado.
    schedule = relationship("WeeklySchedule", back_populates="assignments")

    # pilot expone el piloto asignado.
    pilot = relationship("Pilot", back_populates="assignments")
