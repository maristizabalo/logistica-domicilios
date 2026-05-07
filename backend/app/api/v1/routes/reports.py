"""Endpoints para reportes operativos."""

from datetime import date

from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.report import WeeklyReport
from app.services.report_service import ReportService


# router contiene las rutas HTTP de reportes.
router = APIRouter()


@router.get("/weekly", response_model=WeeklyReport)
def get_weekly_report(week_start: date, db: Session = Depends(get_db)) -> WeeklyReport:
    """Devuelve reporte semanal en JSON."""

    # service construye el reporte reutilizable.
    service = ReportService(db)
    return service.build_weekly_report(week_start)


@router.get("/weekly.xlsx")
def download_weekly_excel(week_start: date, db: Session = Depends(get_db)) -> Response:
    """Descarga reporte semanal en Excel."""

    # service genera los bytes del archivo xlsx.
    service = ReportService(db)

    # content contiene el archivo en memoria.
    content = service.build_weekly_excel(week_start)
    return Response(
        content=content,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": 'attachment; filename="reporte-semanal.xlsx"'},
    )


@router.get("/weekly.pdf")
def download_weekly_pdf(week_start: date, db: Session = Depends(get_db)) -> Response:
    """Descarga reporte semanal en PDF."""

    # service genera los bytes del archivo PDF.
    service = ReportService(db)

    # content contiene el PDF en memoria.
    content = service.build_weekly_pdf(week_start)
    return Response(
        content=content,
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="reporte-semanal.pdf"'},
    )
