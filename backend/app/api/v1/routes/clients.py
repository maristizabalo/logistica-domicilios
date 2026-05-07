"""Endpoints para administrar clientes."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.client_repository import ClientRepository
from app.schemas.client import ClientCreate, ClientRead, ClientUpdate
from app.schemas.common import MessageResponse
from app.services.exceptions import NotFoundError


# router contiene las rutas HTTP de clientes.
router = APIRouter()


@router.get("", response_model=list[ClientRead])
def list_clients(active_only: bool = False, db: Session = Depends(get_db)) -> list[ClientRead]:
    """Lista clientes registrados."""

    # repository concentra el acceso a datos de clientes.
    repository = ClientRepository(db)

    # clients contiene el resultado filtrado o completo.
    clients = repository.list_active() if active_only else repository.list()
    return [ClientRead.model_validate(client) for client in clients]


@router.post("", response_model=ClientRead, status_code=201)
def create_client(payload: ClientCreate, db: Session = Depends(get_db)) -> ClientRead:
    """Crea un cliente nuevo."""

    # repository crea el cliente en base de datos.
    repository = ClientRepository(db)
    return ClientRead.model_validate(repository.create(payload))


@router.get("/{client_id}", response_model=ClientRead)
def get_client(client_id: int, db: Session = Depends(get_db)) -> ClientRead:
    """Obtiene un cliente por identificador."""

    # repository busca el cliente solicitado.
    repository = ClientRepository(db)

    # client es el cliente encontrado o None.
    client = repository.get(client_id)
    if not client:
        raise NotFoundError("El cliente no existe.")
    return ClientRead.model_validate(client)


@router.patch("/{client_id}", response_model=ClientRead)
def update_client(client_id: int, payload: ClientUpdate, db: Session = Depends(get_db)) -> ClientRead:
    """Actualiza datos de un cliente."""

    # repository administra la actualizacion.
    repository = ClientRepository(db)

    # client es el registro que se modificara.
    client = repository.get(client_id)
    if not client:
        raise NotFoundError("El cliente no existe.")
    return ClientRead.model_validate(repository.update(client, payload))


@router.delete("/{client_id}", response_model=MessageResponse)
def deactivate_client(client_id: int, db: Session = Depends(get_db)) -> MessageResponse:
    """Desactiva un cliente sin borrar su historial."""

    # repository administra el cambio de estado.
    repository = ClientRepository(db)

    # client es el registro que se desactivara.
    client = repository.get(client_id)
    if not client:
        raise NotFoundError("El cliente no existe.")
    repository.update(client, {"is_active": False})
    return MessageResponse(message="Cliente desactivado correctamente.")
