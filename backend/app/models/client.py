"""Modelo ORM para clientes."""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Client(Base):
    """Empresa o cliente que solicita apoyo logistico."""

    __tablename__ = "clients"

    # id identifica de forma unica al cliente.
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # name guarda el nombre comercial del cliente.
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True)

    # contact_name guarda la persona de contacto operativo.
    contact_name: Mapped[str] = mapped_column(String(120))

    # phone guarda el telefono principal del cliente o contacto.
    phone: Mapped[str] = mapped_column(String(40))

    # notes conserva observaciones generales sobre la operacion del cliente.
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    # is_active permite desactivar clientes sin perder historial.
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, index=True)

    # created_at registra cuando se creo el cliente.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # updated_at registra la ultima modificacion del cliente.
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # operation_points relaciona el cliente con sus puntos de operacion.
    operation_points = relationship("OperationPoint", back_populates="client", cascade="all, delete-orphan")
