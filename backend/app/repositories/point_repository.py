"""Repositorio de puntos de operacion."""

from sqlalchemy.orm import Session, joinedload

from app.models.operation_point import OperationPoint
from app.repositories.base import BaseRepository


class PointRepository(BaseRepository[OperationPoint]):
    """Consultas especificas para puntos logisticos."""

    def __init__(self, db: Session) -> None:
        """Inicializa el repositorio con el modelo OperationPoint."""

        super().__init__(db, OperationPoint)

    def list_filtered(
        self,
        client_id: int | None = None,
        active_only: bool = False,
        skip: int = 0,
        limit: int = 100,
    ) -> list[OperationPoint]:
        """Lista puntos filtrando por cliente o estado cuando aplica."""

        # query acumula filtros sin ejecutar hasta el final.
        query = self.db.query(OperationPoint).options(joinedload(OperationPoint.client))
        if client_id:
            query = query.filter(OperationPoint.client_id == client_id)
        if active_only:
            query = query.filter(OperationPoint.is_active.is_(True))
        return query.order_by(OperationPoint.name).offset(skip).limit(limit).all()
