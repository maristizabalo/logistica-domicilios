import { CalendarPlus, Copy, Plus } from "lucide-react";
import { FormEvent, useEffect, useState } from "react";
import { api } from "../../api/http";
import { EmptyState } from "../../components/EmptyState";
import { PageHeader } from "../../components/PageHeader";
import { StatusBadge } from "../../components/StatusBadge";
import type { OperationPoint, WeeklySchedule } from "../../types/domain";

// ScheduleForm guarda los campos para crear un turno.
interface ScheduleForm {
  // point_id relaciona el turno con un punto.
  point_id: string;
  // service_date indica fecha del servicio.
  service_date: string;
  // start_time indica hora de inicio.
  start_time: string;
  // end_time indica hora de fin.
  end_time: string;
  // required_pilots indica cantidad requerida.
  required_pilots: string;
  // template_name etiqueta la programacion.
  template_name: string;
  // notes contiene instrucciones.
  notes: string;
}

// DuplicateForm guarda datos para copiar una semana.
interface DuplicateForm {
  // source_week_start indica semana origen.
  source_week_start: string;
  // target_week_start indica semana destino.
  target_week_start: string;
  // template_name etiqueta la copia.
  template_name: string;
}

// todayIso entrega la fecha actual en formato HTML date.
function todayIso(): string {
  // now representa la fecha actual del navegador.
  const now = new Date();
  return now.toISOString().slice(0, 10);
}

// initialForm define valores iniciales para turnos.
const initialForm: ScheduleForm = {
  point_id: "",
  service_date: todayIso(),
  start_time: "08:00",
  end_time: "18:00",
  required_pilots: "1",
  template_name: "",
  notes: "",
};

// initialDuplicateForm define valores iniciales para duplicar semana.
const initialDuplicateForm: DuplicateForm = {
  source_week_start: todayIso(),
  target_week_start: todayIso(),
  template_name: "",
};

// SchedulesPage administra la programacion semanal.
export function SchedulesPage() {
  // schedules guarda turnos existentes.
  const [schedules, setSchedules] = useState<WeeklySchedule[]>([]);

  // points guarda puntos activos para seleccionar.
  const [points, setPoints] = useState<OperationPoint[]>([]);

  // form guarda datos del turno nuevo.
  const [form, setForm] = useState<ScheduleForm>(initialForm);

  // duplicateForm guarda datos de reutilizacion semanal.
  const [duplicateForm, setDuplicateForm] = useState<DuplicateForm>(initialDuplicateForm);

  // error conserva errores de API.
  const [error, setError] = useState<string | null>(null);

  // saving indica envio activo de formulario.
  const [saving, setSaving] = useState(false);

  // loadData trae puntos y turnos.
  const loadData = async () => {
    try {
      setError(null);
      const [pointRows, scheduleRows] = await Promise.all([api.points(true), api.schedules()]);
      setPoints(pointRows);
      setSchedules(scheduleRows);
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo cargar la programacion.");
    }
  };

  useEffect(() => {
    void loadData();
  }, []);

  // handleSubmit crea un turno.
  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    try {
      await api.createSchedule({
        point_id: Number(form.point_id),
        service_date: form.service_date,
        start_time: form.start_time,
        end_time: form.end_time,
        required_pilots: Number(form.required_pilots),
        template_name: form.template_name || null,
        notes: form.notes,
      });
      setForm({ ...initialForm, service_date: form.service_date });
      await loadData();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo crear el turno.");
    } finally {
      setSaving(false);
    }
  };

  // handleDuplicate copia una semana de turnos.
  const handleDuplicate = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    try {
      await api.duplicateWeek({
        source_week_start: duplicateForm.source_week_start,
        target_week_start: duplicateForm.target_week_start,
        template_name: duplicateForm.template_name || undefined,
      });
      await loadData();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo duplicar la semana.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <section className="page-stack">
      <PageHeader title="Programacion" subtitle="Turnos por fecha, punto y cantidad requerida" />
      {error ? <div className="notice danger">{error}</div> : null}

      <section className="panel">
        <div className="panel-header">
          <h2>Nuevo turno</h2>
          <CalendarPlus size={18} aria-hidden="true" />
        </div>
        <form className="form-grid" onSubmit={handleSubmit}>
          <label>
            Punto
            <select
              onChange={(event) => setForm({ ...form, point_id: event.target.value })}
              required
              value={form.point_id}
            >
              <option value="">Seleccionar</option>
              {points.map((point) => (
                <option key={point.id} value={point.id}>
                  {point.client_name} | {point.name}
                </option>
              ))}
            </select>
          </label>
          <label>
            Fecha
            <input onChange={(event) => setForm({ ...form, service_date: event.target.value })} required type="date" value={form.service_date} />
          </label>
          <label>
            Inicio
            <input onChange={(event) => setForm({ ...form, start_time: event.target.value })} required type="time" value={form.start_time} />
          </label>
          <label>
            Fin
            <input onChange={(event) => setForm({ ...form, end_time: event.target.value })} required type="time" value={form.end_time} />
          </label>
          <label>
            Pilotos
            <input
              min={1}
              onChange={(event) => setForm({ ...form, required_pilots: event.target.value })}
              required
              type="number"
              value={form.required_pilots}
            />
          </label>
          <label>
            Plantilla
            <input onChange={(event) => setForm({ ...form, template_name: event.target.value })} value={form.template_name} />
          </label>
          <label className="wide-field">
            Observaciones
            <textarea onChange={(event) => setForm({ ...form, notes: event.target.value })} value={form.notes} />
          </label>
          <button className="icon-button text-button submit-button" disabled={saving} type="submit">
            <Plus size={17} aria-hidden="true" />
            Guardar
          </button>
        </form>
      </section>

      <section className="panel compact-panel">
        <div className="panel-header">
          <h2>Duplicar semana</h2>
          <Copy size={18} aria-hidden="true" />
        </div>
        <form className="form-grid compact-form" onSubmit={handleDuplicate}>
          <label>
            Semana origen
            <input
              onChange={(event) => setDuplicateForm({ ...duplicateForm, source_week_start: event.target.value })}
              required
              type="date"
              value={duplicateForm.source_week_start}
            />
          </label>
          <label>
            Semana destino
            <input
              onChange={(event) => setDuplicateForm({ ...duplicateForm, target_week_start: event.target.value })}
              required
              type="date"
              value={duplicateForm.target_week_start}
            />
          </label>
          <label>
            Plantilla
            <input
              onChange={(event) => setDuplicateForm({ ...duplicateForm, template_name: event.target.value })}
              value={duplicateForm.template_name}
            />
          </label>
          <button className="icon-button text-button submit-button" disabled={saving} type="submit">
            <Copy size={17} aria-hidden="true" />
            Duplicar
          </button>
        </form>
      </section>

      <section className="panel">
        <div className="panel-header">
          <h2>Turnos</h2>
          <span>{schedules.length} registros</span>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Fecha</th>
                <th>Cliente</th>
                <th>Punto</th>
                <th>Horario</th>
                <th>Cobertura</th>
              </tr>
            </thead>
            <tbody>
              {schedules.map((schedule) => (
                <tr key={schedule.id}>
                  <td>{schedule.service_date}</td>
                  <td>{schedule.client_name}</td>
                  <td>
                    <strong>{schedule.point_name}</strong>
                    <small>{schedule.template_name || "Sin plantilla"}</small>
                  </td>
                  <td>
                    {schedule.start_time.slice(0, 5)} - {schedule.end_time.slice(0, 5)}
                  </td>
                  <td>
                    <StatusBadge tone={schedule.missing_pilots === 0 ? "ok" : "danger"}>
                      {schedule.assigned_pilots}/{schedule.required_pilots}
                    </StatusBadge>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {schedules.length === 0 ? <EmptyState title="Sin turnos programados" /> : null}
        </div>
      </section>
    </section>
  );
}
