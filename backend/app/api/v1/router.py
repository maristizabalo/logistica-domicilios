"""Router principal de la API v1."""

from fastapi import APIRouter

from app.api.v1.routes import assignments, clients, dashboard, observations, pilots, points, reports, schedules


# api_router agrupa todos los modulos funcionales bajo un prefijo comun.
api_router = APIRouter()
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
api_router.include_router(clients.router, prefix="/clients", tags=["clients"])
api_router.include_router(points.router, prefix="/points", tags=["points"])
api_router.include_router(pilots.router, prefix="/pilots", tags=["pilots"])
api_router.include_router(schedules.router, prefix="/schedules", tags=["schedules"])
api_router.include_router(assignments.router, prefix="/assignments", tags=["assignments"])
api_router.include_router(observations.router, prefix="/observations", tags=["observations"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
