"""Servicio de reportes Excel, PDF y JSON."""

from datetime import date, datetime, timedelta
from io import BytesIO

from openpyxl import Workbook
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from sqlalchemy.orm import Session

from app.repositories.schedule_repository import ScheduleRepository
from app.schemas.report import WeeklyReport, WeeklyReportRow
from app.services.presenters import schedule_to_coverage


class ReportService:
    """Genera reportes operativos reutilizando datos de programacion."""

    def __init__(self, db: Session) -> None:
        """Recibe la sesion y prepara repositorios."""

        # schedule_repository consulta turnos y sus relaciones.
        self.schedule_repository = ScheduleRepository(db)

    def build_weekly_report(self, week_start: date) -> WeeklyReport:
        """Construye el reporte semanal en formato JSON."""

        # week_end cierra el rango de siete dias.
        week_end = week_start + timedelta(days=6)

        # schedules contiene los turnos del periodo.
        schedules = self.schedule_repository.list_filtered(week_start, week_end, limit=1000)

        # rows acumula filas listas para exportar.
        rows: list[WeeklyReportRow] = []
        for schedule in schedules:
            # coverage resume cobertura de un turno.
            coverage = schedule_to_coverage(schedule)

            # start_dt permite calcular duracion del turno.
            start_dt = datetime.combine(schedule.service_date, schedule.start_time)

            # end_dt permite calcular duracion del turno.
            end_dt = datetime.combine(schedule.service_date, schedule.end_time)

            # worked_hours estima horas programadas efectivas asignadas.
            worked_hours = round(((end_dt - start_dt).total_seconds() / 3600) * coverage.assigned_pilots, 2)

            rows.append(
                WeeklyReportRow(
                    client_name=coverage.client_name,
                    point_name=coverage.point_name,
                    service_date=coverage.service_date,
                    start_time=coverage.start_time,
                    end_time=coverage.end_time,
                    required_pilots=coverage.required_pilots,
                    assigned_pilots=coverage.assigned_pilots,
                    missing_pilots=coverage.missing_pilots,
                    worked_hours=worked_hours,
                )
            )

        return WeeklyReport(week_start=week_start.isoformat(), week_end=week_end.isoformat(), rows=rows)

    def build_weekly_excel(self, week_start: date) -> bytes:
        """Genera un archivo Excel del reporte semanal."""

        # report contiene los datos normalizados del periodo.
        report = self.build_weekly_report(week_start)

        # workbook representa el archivo Excel en memoria.
        workbook = Workbook()

        # sheet es la hoja principal del reporte.
        sheet = workbook.active
        sheet.title = "Reporte semanal"

        # headers define los titulos de columna.
        headers = [
            "Cliente",
            "Punto",
            "Fecha",
            "Inicio",
            "Fin",
            "Pilotos requeridos",
            "Pilotos asignados",
            "Pilotos faltantes",
            "Horas trabajadas",
        ]
        sheet.append(headers)
        for row in report.rows:
            sheet.append(
                [
                    row.client_name,
                    row.point_name,
                    row.service_date,
                    row.start_time,
                    row.end_time,
                    row.required_pilots,
                    row.assigned_pilots,
                    row.missing_pilots,
                    row.worked_hours,
                ]
            )

        # output almacena los bytes del xlsx antes de responder.
        output = BytesIO()
        workbook.save(output)
        return output.getvalue()

    def build_weekly_pdf(self, week_start: date) -> bytes:
        """Genera un PDF sencillo con el resumen semanal."""

        # report contiene los datos del periodo.
        report = self.build_weekly_report(week_start)

        # output almacena los bytes del PDF en memoria.
        output = BytesIO()

        # pdf es el lienzo del documento.
        pdf = canvas.Canvas(output, pagesize=letter)

        # y controla la posicion vertical de escritura.
        y = 750
        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(40, y, f"Reporte semanal {report.week_start} a {report.week_end}")
        y -= 28
        pdf.setFont("Helvetica", 9)

        for row in report.rows:
            if y < 60:
                pdf.showPage()
                pdf.setFont("Helvetica", 9)
                y = 750
            pdf.drawString(
                40,
                y,
                f"{row.service_date} | {row.client_name} | {row.point_name} | "
                f"{row.start_time}-{row.end_time} | Req: {row.required_pilots} | "
                f"Asig: {row.assigned_pilots} | Faltan: {row.missing_pilots}",
            )
            y -= 16

        pdf.save()
        return output.getvalue()
