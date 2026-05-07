"""Repositorio de pilotos."""

from sqlalchemy.orm import Session

from app.models.pilot import Pilot
from app.repositories.base import BaseRepository


class PilotRepository(BaseRepository[Pilot]):
    """Consultas especificas para pilotos."""

    def __init__(self, db: Session) -> None:
        """Inicializa el repositorio con el modelo Pilot."""

        super().__init__(db, Pilot)

    def list_filtered(self, active_only: bool = False, skip: int = 0, limit: int = 100) -> list[Pilot]:
        """Lista pilotos aplicando filtro de activos si se solicita."""

        # query representa la consulta base de pilotos.
        query = self.db.query(Pilot)
        if active_only:
            query = query.filter(Pilot.is_active.is_(True))
        return query.order_by(Pilot.full_name).offset(skip).limit(limit).all()
