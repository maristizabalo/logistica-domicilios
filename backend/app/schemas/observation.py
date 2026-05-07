"""Esquemas de API para observaciones."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.core.enums import ObservationEntity


class ObservationCreate(BaseModel):
    """Datos necesarios para crear una observacion."""

    # entity_type indica que tipo de registro recibe la observacion.
    entity_type: ObservationEntity

    # entity_id identifica el registro observado.
    entity_id: int = Field(gt=0)

    # content contiene el comentario operativo.
    content: str = Field(min_length=3)

    # created_by guarda quien escribio la observacion.
    created_by: str = Field(default="Operacion", max_length=120)


class ObservationRead(ObservationCreate):
    """Observacion devuelta por la API."""

    model_config = ConfigDict(from_attributes=True)

    # id identifica la observacion.
    id: int

    # created_at registra cuando se creo.
    created_at: datetime
