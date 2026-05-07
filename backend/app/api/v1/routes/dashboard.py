"""Endpoints para el panel principal."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.dashboard import DashboardSummary
from app.services.dashboard_service import DashboardService


# router contiene las rutas HTTP del dashboard.
router = APIRouter()


@router.get("/summary", response_model=DashboardSummary)
def get_dashboard_summary(db: Session = Depends(get_db)) -> DashboardSummary:
    """Devuelve indicadores y alertas operativas."""

    # service calcula metricas de cobertura y disponibilidad.
    service = DashboardService(db)
    return service.get_summary()
