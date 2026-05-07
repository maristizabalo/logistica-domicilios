"""Repositorio de clientes."""

from sqlalchemy.orm import Session

from app.models.client import Client
from app.repositories.base import BaseRepository


class ClientRepository(BaseRepository[Client]):
    """Consultas especificas para clientes."""

    def __init__(self, db: Session) -> None:
        """Inicializa el repositorio con el modelo Client."""

        super().__init__(db, Client)

    def list_active(self) -> list[Client]:
        """Devuelve solo clientes activos."""

        return self.db.query(Client).filter(Client.is_active.is_(True)).order_by(Client.name).all()
