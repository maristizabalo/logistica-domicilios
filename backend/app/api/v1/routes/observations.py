"""Endpoints para observaciones operativas."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.observation_repository import ObservationRepository
from app.schemas.observation import ObservationCreate, ObservationRead


# router contiene las rutas HTTP de observaciones.
router = APIRouter()


@router.post("", response_model=ObservationRead, status_code=201)
def create_observation(payload: ObservationCreate, db: Session = Depends(get_db)) -> ObservationRead:
    """Crea una observacion para una entidad del sistema."""

    # repository persiste la observacion.
    repository = ObservationRepository(db)
    return ObservationRead.model_validate(repository.create(payload))


@router.get("/{entity_type}/{entity_id}", response_model=list[ObservationRead])
def list_observations(entity_type: str, entity_id: int, db: Session = Depends(get_db)) -> list[ObservationRead]:
    """Lista observaciones de una entidad concreta."""

    # repository consulta observaciones historicas.
    repository = ObservationRepository(db)

    # observations contiene los comentarios encontrados.
    observations = repository.list_for_entity(entity_type, entity_id)
    return [ObservationRead.model_validate(observation) for observation in observations]
