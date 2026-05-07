"""Endpoints para puntos de operacion."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.client_repository import ClientRepository
from app.repositories.point_repository import PointRepository
from app.schemas.common import MessageResponse
from app.schemas.operation_point import OperationPointCreate, OperationPointRead, OperationPointUpdate
from app.services.exceptions import NotFoundError
from app.services.presenters import point_to_read


# router contiene las rutas HTTP de puntos.
router = APIRouter()


@router.get("", response_model=list[OperationPointRead])
def list_points(
    client_id: int | None = None,
    active_only: bool = False,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
) -> list[OperationPointRead]:
    """Lista puntos filtrados por cliente o estado."""

    # repository concentra las consultas de puntos.
    repository = PointRepository(db)

    # points contiene los puntos encontrados.
    points = repository.list_filtered(client_id=client_id, active_only=active_only, skip=skip, limit=limit)
    return [point_to_read(point) for point in points]


@router.post("", response_model=OperationPointRead, status_code=201)
def create_point(payload: OperationPointCreate, db: Session = Depends(get_db)) -> OperationPointRead:
    """Crea un punto de operacion."""

    # client_repository valida que el cliente exista.
    client_repository = ClientRepository(db)
    if not client_repository.get(payload.client_id):
        raise NotFoundError("El cliente asociado no existe.")

    # point_repository persiste el nuevo punto.
    point_repository = PointRepository(db)
    point = point_repository.create(payload)
    return point_to_read(point)


@router.patch("/{point_id}", response_model=OperationPointRead)
def update_point(point_id: int, payload: OperationPointUpdate, db: Session = Depends(get_db)) -> OperationPointRead:
    """Actualiza un punto existente."""

    # point_repository administra la actualizacion.
    point_repository = PointRepository(db)

    # point es el registro que se modificara.
    point = point_repository.get(point_id)
    if not point:
        raise NotFoundError("El punto no existe.")

    # client_id valida cambio de cliente si fue enviado.
    if payload.client_id and not ClientRepository(db).get(payload.client_id):
        raise NotFoundError("El cliente asociado no existe.")

    updated_point = point_repository.update(point, payload)
    return point_to_read(updated_point)


@router.delete("/{point_id}", response_model=MessageResponse)
def deactivate_point(point_id: int, db: Session = Depends(get_db)) -> MessageResponse:
    """Desactiva un punto sin borrar programacion historica."""

    # repository administra el cambio de estado.
    repository = PointRepository(db)

    # point es el registro a desactivar.
    point = repository.get(point_id)
    if not point:
        raise NotFoundError("El punto no existe.")
    repository.update(point, {"is_active": False})
    return MessageResponse(message="Punto desactivado correctamente.")
