"""Modelo ORM para programacion semanal."""

from datetime import date, datetime, time

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class WeeklySchedule(Base):
    """Turno requerido por un punto en una fecha y horario concreto."""

    __tablename__ = "weekly_schedules"

    # id identifica de forma unica el turno programado.
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # point_id conecta el turno con el punto de operacion.
    point_id: Mapped[int] = mapped_column(ForeignKey("operation_points.id"), index=True)

    # service_date indica el dia exacto en que se presta el servicio.
    service_date: Mapped[date] = mapped_column(Date, index=True)

    # start_time guarda la hora de inicio del turno.
    start_time: Mapped[time] = mapped_column(Time)

    # end_time guarda la hora de cierre del turno.
    end_time: Mapped[time] = mapped_column(Time)

    # required_pilots define cuantos pilotos necesita el punto.
    required_pilots: Mapped[int] = mapped_column(Integer)

    # template_name permite reutilizar programaciones recurrentes.
    template_name: Mapped[str | None] = mapped_column(String(120), nullable=True, index=True)

    # notes guarda instrucciones particulares del turno.
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    # created_at registra cuando se creo el turno.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # updated_at registra la ultima modificacion del turno.
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # point expone el punto asociado al turno.
    point = relationship("OperationPoint", back_populates="schedules")

    # assignments contiene los pilotos asignados a este turno.
    assignments = relationship("Assignment", back_populates="schedule", cascade="all, delete-orphan")
