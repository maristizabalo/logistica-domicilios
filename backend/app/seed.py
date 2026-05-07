"""Datos semilla para probar el MVP rapidamente."""

from datetime import date, time, timedelta

from app.core.database import SessionLocal, init_db
from app.models.assignment import Assignment
from app.models.client import Client
from app.models.operation_point import OperationPoint
from app.models.pilot import Pilot
from app.models.weekly_schedule import WeeklySchedule


def seed() -> None:
    """Crea datos iniciales si la base esta vacia."""

    # init_db asegura que existan tablas antes de insertar registros.
    init_db()

    # db representa la sesion de trabajo del script.
    db = SessionLocal()
    try:
        # existing_client evita duplicar datos si el script se ejecuta varias veces.
        existing_client = db.query(Client).first()
        if existing_client:
            print("La base ya tiene datos. No se insertaron semillas.")
            return

        # client representa una empresa de ejemplo.
        client = Client(
            name="Rappi Express",
            contact_name="Carlos Ramirez",
            phone="3000000000",
            notes="Turnos nocturnos y fines de semana.",
        )

        # point representa un punto operacional de ejemplo.
        point = OperationPoint(
            client=client,
            name="CC Andino",
            address="Calle 82 # 12-21",
            notes="Ingreso por zona de carga.",
        )

        # pilots contiene pilotos iniciales para asignaciones.
        pilots = [
            Pilot(
                full_name="Andres Moreno",
                phone="3111111111",
                document_number="100000001",
                vehicle_type="motorcycle",
                vehicle_plate="ABC12D",
                availability="Lunes a sabado",
                neighborhood="Chapinero",
                eps="Sura",
                arl="Positiva",
                experience_years=3,
                notes="Excelente servicio.",
            ),
            Pilot(
                full_name="Laura Gomez",
                phone="3222222222",
                document_number="100000002",
                vehicle_type="bicycle",
                availability="Mananas",
                neighborhood="Teusaquillo",
                eps="Sanitas",
                arl="Sura",
                experience_years=2,
                notes="No asignar domingos.",
            ),
        ]

        # next_monday calcula una fecha cercana para el turno de ejemplo.
        today = date.today()
        next_monday = today + timedelta(days=(7 - today.weekday()) % 7)

        # schedule representa una necesidad de pilotos.
        schedule = WeeklySchedule(
            point=point,
            service_date=next_monday,
            start_time=time(8, 0),
            end_time=time(18, 0),
            required_pilots=2,
            template_name="Semana base",
            notes="Llegar 15 minutos antes.",
        )

        # assignment cubre parcialmente el turno de ejemplo.
        assignment = Assignment(schedule=schedule, pilot=pilots[0], notes="Asignacion inicial.")

        db.add_all([client, point, *pilots, schedule, assignment])
        db.commit()
        print("Datos semilla creados correctamente.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
