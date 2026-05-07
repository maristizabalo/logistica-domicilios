"""Endpoints para pilotos domiciliarios."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.pilot_repository import PilotRepository
from app.schemas.common import MessageResponse
from app.schemas.pilot import PilotCreate, PilotRead, PilotUpdate
from app.services.exceptions import NotFoundError


# router contiene las rutas HTTP de pilotos.
router = APIRouter()


@router.get("", response_model=list[PilotRead])
def list_pilots(
    active_only: bool = False,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
) -> list[PilotRead]:
    """Lista pilotos registrados."""

    # repository concentra las consultas de pilotos.
    repository = PilotRepository(db)

    # pilots contiene los registros encontrados.
    pilots = repository.list_filtered(active_only=active_only, skip=skip, limit=limit)
    return [PilotRead.model_validate(pilot) for pilot in pilots]


@router.post("", response_model=PilotRead, status_code=201)
def create_pilot(payload: PilotCreate, db: Session = Depends(get_db)) -> PilotRead:
    """Crea un piloto nuevo."""

    # repository persiste el piloto.
    repository = PilotRepository(db)
    return PilotRead.model_validate(repository.create(payload))


@router.get("/{pilot_id}", response_model=PilotRead)
def get_pilot(pilot_id: int, db: Session = Depends(get_db)) -> PilotRead:
    """Obtiene detalle de un piloto."""

    # repository busca el registro.
    repository = PilotRepository(db)

    # pilot es el registro encontrado.
    pilot = repository.get(pilot_id)
    if not pilot:
        raise NotFoundError("El piloto no existe.")
    return PilotRead.model_validate(pilot)


@router.patch("/{pilot_id}", response_model=PilotRead)
def update_pilot(pilot_id: int, payload: PilotUpdate, db: Session = Depends(get_db)) -> PilotRead:
    """Actualiza datos de un piloto."""

    # repository administra la actualizacion.
    repository = PilotRepository(db)

    # pilot es el registro que se modificara.
    pilot = repository.get(pilot_id)
    if not pilot:
        raise NotFoundError("El piloto no existe.")
    return PilotRead.model_validate(repository.update(pilot, payload))


@router.delete("/{pilot_id}", response_model=MessageResponse)
def deactivate_pilot(pilot_id: int, db: Session = Depends(get_db)) -> MessageResponse:
    """Desactiva un piloto sin borrar su historial."""

    # repository administra el cambio de estado.
    repository = PilotRepository(db)

    # pilot es el registro que se desactivara.
    pilot = repository.get(pilot_id)
    if not pilot:
        raise NotFoundError("El piloto no existe.")
    repository.update(pilot, {"is_active": False})
    return MessageResponse(message="Piloto desactivado correctamente.")
