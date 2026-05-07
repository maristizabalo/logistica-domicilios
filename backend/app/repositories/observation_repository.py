"""Repositorio de observaciones."""

from sqlalchemy.orm import Session

from app.models.observation import Observation
from app.repositories.base import BaseRepository


class ObservationRepository(BaseRepository[Observation]):
    """Consultas especificas para observaciones."""

    def __init__(self, db: Session) -> None:
        """Inicializa el repositorio con el modelo Observation."""

        super().__init__(db, Observation)

    def list_for_entity(self, entity_type: str, entity_id: int) -> list[Observation]:
        """Lista observaciones de una entidad especifica."""

        return (
            self.db.query(Observation)
            .filter(Observation.entity_type == entity_type, Observation.entity_id == entity_id)
            .order_by(Observation.created_at.desc())
            .all()
        )
