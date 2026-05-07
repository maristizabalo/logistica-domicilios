"""Modelo ORM para observaciones historicas."""

from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Observation(Base):
    """Comentario operativo ligado a cliente, punto, piloto, turno o asignacion."""

    __tablename__ = "observations"

    # id identifica de forma unica la observacion.
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # entity_type indica el tipo de entidad observada.
    entity_type: Mapped[str] = mapped_column(String(40), index=True)

    # entity_id guarda el identificador de la entidad observada.
    entity_id: Mapped[int] = mapped_column(Integer, index=True)

    # content guarda el texto de la observacion.
    content: Mapped[str] = mapped_column(Text)

    # created_by identifica quien registro la observacion.
    created_by: Mapped[str] = mapped_column(String(120), default="Operacion")

    # created_at registra cuando se escribio la observacion.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
