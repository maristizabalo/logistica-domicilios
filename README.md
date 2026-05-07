# Ruben Dispatch

Sistema MVP para coordinar clientes, puntos, pilotos, programacion semanal, asignaciones y reportes de una operacion de mensajeria tercerizada.

## Stack

- Backend: FastAPI, SQLAlchemy, Pydantic.
- Frontend: React, TypeScript, Vite, lucide-react.
- Base de datos: SQLite por defecto para iniciar rapido; PostgreSQL recomendado con `docker-compose.yml`.

## Ejecutar Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m app.seed
uvicorn app.main:app --reload
```

API local:

- http://localhost:8000
- http://localhost:8000/docs

## Ejecutar Frontend

```powershell
cd frontend
npm install
npm run dev
```

Frontend local:

- http://localhost:5173

## PostgreSQL opcional

```powershell
docker compose up -d
```

Luego configura:

```powershell
$env:DATABASE_URL="postgresql+psycopg://ruben:ruben_dev_password@localhost:5432/ruben_dispatch"
```

El driver `psycopg` ya queda incluido en `backend/requirements.txt`.

## Modulos incluidos

- Dashboard con indicadores y alertas de cobertura.
- Clientes con activacion/desactivacion.
- Puntos asociados a clientes.
- Pilotos con vehiculo, disponibilidad, EPS/ARL y observaciones.
- Programacion semanal con plantillas y duplicacion de semana.
- Asignaciones con validacion de cupo y cruce horario.
- Reportes semanales en JSON, Excel y PDF.

## Estructura

```text
backend/app/
  api/              Rutas HTTP versionadas
  core/             Configuracion, base de datos y enumeraciones
  models/           Modelos ORM
  repositories/     Acceso a datos
  schemas/          Validaciones Pydantic
  services/         Reglas de negocio

frontend/src/
  api/              Cliente HTTP
  components/       Componentes compartidos
  features/         Pantallas por modulo
  types/            Tipos de dominio
```
