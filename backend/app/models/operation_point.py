"""Modelo ORM para puntos de operacion."""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class OperationPoint(Base):
    """Sede, tienda o punto logistico perteneciente a un cliente."""

    __tablename__ = "operation_points"

    # id identifica de forma unica al punto de operacion.
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # client_id conecta el punto con su cliente propietario.
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), index=True)

    # name guarda el nombre del punto, por ejemplo "CC Andino".
    name: Mapped[str] = mapped_column(String(120), index=True)

    # address guarda la direccion fisica del punto.
    address: Mapped[str] = mapped_column(String(180))

    # notes conserva detalles utiles para operar en ese punto.
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    # is_active permite ocultar puntos cerrados sin borrar su historial.
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, index=True)

    # created_at registra cuando se creo el punto.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # updated_at registra la ultima modificacion del punto.
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # client expone el cliente asociado al punto.
    client = relationship("Client", back_populates="operation_points")

    # schedules relaciona el punto con sus turnos programados.
    schedules = relationship("WeeklySchedule", back_populates="point", cascade="all, delete-orphan")
