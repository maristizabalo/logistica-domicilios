"""Modelo ORM para pilotos o domiciliarios."""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Pilot(Base):
    """Domiciliario tercerizado disponible para asignaciones."""

    __tablename__ = "pilots"

    # id identifica de forma unica al piloto.
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # full_name guarda el nombre completo del piloto.
    full_name: Mapped[str] = mapped_column(String(140), index=True)

    # phone guarda el numero de contacto principal.
    phone: Mapped[str] = mapped_column(String(40))

    # document_number guarda el documento legal del piloto.
    document_number: Mapped[str] = mapped_column(String(60), unique=True, index=True)

    # vehicle_type clasifica el medio de transporte.
    vehicle_type: Mapped[str] = mapped_column(String(40))

    # vehicle_plate guarda la placa si aplica.
    vehicle_plate: Mapped[str | None] = mapped_column(String(30), nullable=True)

    # availability describe disponibilidad recurrente o restricciones.
    availability: Mapped[str] = mapped_column(String(180), default="Disponible")

    # neighborhood ayuda a filtrar pilotos por cercania.
    neighborhood: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # eps guarda la EPS registrada del piloto.
    eps: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # arl guarda la ARL registrada del piloto.
    arl: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # experience_years resume experiencia operacional del piloto.
    experience_years: Mapped[int] = mapped_column(Integer, default=0)

    # photo_url permite mostrar una foto sin guardar binarios en la base de datos.
    photo_url: Mapped[str | None] = mapped_column(String(250), nullable=True)

    # notes conserva observaciones internas de desempeno o restricciones.
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    # is_active indica si el piloto puede ser asignado.
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, index=True)

    # created_at registra cuando se creo el piloto.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # updated_at registra la ultima modificacion del piloto.
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # assignments relaciona el piloto con sus asignaciones historicas.
    assignments = relationship("Assignment", back_populates="pilot", cascade="all, delete-orphan")
