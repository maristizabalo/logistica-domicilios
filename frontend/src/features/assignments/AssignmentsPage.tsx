import { Link2Off, Plus, UserRoundCheck } from "lucide-react";
import { FormEvent, useEffect, useMemo, useState } from "react";
import { api } from "../../api/http";
import { EmptyState } from "../../components/EmptyState";
import { PageHeader } from "../../components/PageHeader";
import { StatusBadge } from "../../components/StatusBadge";
import type { Assignment, Pilot, WeeklySchedule } from "../../types/domain";

// AssignmentForm guarda los campos para asignar un piloto.
interface AssignmentForm {
  // schedule_id identifica el turno.
  schedule_id: string;
  // pilot_id identifica el piloto.
  pilot_id: string;
  // notes contiene novedades de asignacion.
  notes: string;
}

// initialForm define valores iniciales del formulario.
const initialForm: AssignmentForm = {
  schedule_id: "",
  pilot_id: "",
  notes: "",
};

// AssignmentsPage asigna pilotos y muestra cruces detectados por backend.
export function AssignmentsPage() {
  // assignments guarda asignaciones existentes.
  const [assignments, setAssignments] = useState<Assignment[]>([]);

  // schedules guarda turnos disponibles.
  const [schedules, setSchedules] = useState<WeeklySchedule[]>([]);

  // pilots guarda pilotos activos.
  const [pilots, setPilots] = useState<Pilot[]>([]);

  // form guarda datos digitados.
  const [form, setForm] = useState<AssignmentForm>(initialForm);

  // error conserva mensajes de conflicto o fallo.
  const [error, setError] = useState<string | null>(null);

  // saving indica si hay envio activo.
  const [saving, setSaving] = useState(false);

  // selectedSchedule representa el turno elegido.
  const selectedSchedule = useMemo(
    () => schedules.find((schedule) => schedule.id === Number(form.schedule_id)),
    [form.schedule_id, schedules],
  );

  // loadData trae turnos, pilotos y asignaciones.
  const loadData = async () => {
    try {
      setError(null);
      const [scheduleRows, pilotRows, assignmentRows] = await Promise.all([
        api.schedules(),
        api.pilots(true),
        api.assignments(),
      ]);
      setSchedules(scheduleRows);
      setPilots(pilotRows);
      setAssignments(assignmentRows);
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudieron cargar asignaciones.");
    }
  };

  useEffect(() => {
    void loadData();
  }, []);

  // handleSubmit crea la asignacion.
  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    try {
      await api.createAssignment({
        schedule_id: Number(form.schedule_id),
        pilot_id: Number(form.pilot_id),
        status: "assigned",
        notes: form.notes,
      });
      setForm(initialForm);
      await loadData();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo asignar el piloto.");
    } finally {
      setSaving(false);
    }
  };

  // handleDelete libera una asignacion.
  const handleDelete = async (id: number) => {
    try {
      setError(null);
      await api.deleteAssignment(id);
      await loadData();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo liberar la asignacion.");
    }
  };

  return (
    <section className="page-stack">
      <PageHeader title="Asignaciones" subtitle="Pilotos por turno con validacion de cupos y cruces" />
      {error ? <div className="notice danger">{error}</div> : null}

      <section className="panel">
        <div className="panel-header">
          <h2>Nueva asignacion</h2>
          <UserRoundCheck size={18} aria-hidden="true" />
        </div>
        <form className="form-grid" onSubmit={handleSubmit}>
          <label className="wide-field">
            Turno
            <select
              onChange={(event) => setForm({ ...form, schedule_id: event.target.value })}
              required
              value={form.schedule_id}
            >
              <option value="">Seleccionar</option>
              {schedules.map((schedule) => (
                <option key={schedule.id} value={schedule.id}>
                  {schedule.service_date} | {schedule.client_name} | {schedule.point_name} | {schedule.start_time.slice(0, 5)}-
                  {schedule.end_time.slice(0, 5)}
                </option>
              ))}
            </select>
          </label>
          <label>
            Piloto
            <select
              onChange={(event) => setForm({ ...form, pilot_id: event.target.value })}
              required
              value={form.pilot_id}
            >
              <option value="">Seleccionar</option>
              {pilots.map((pilot) => (
                <option key={pilot.id} value={pilot.id}>
                  {pilot.full_name} | {pilot.vehicle_type}
                </option>
              ))}
            </select>
          </label>
          <label>
            Observaciones
            <input onChange={(event) => setForm({ ...form, notes: event.target.value })} value={form.notes} />
          </label>
          <button className="icon-button text-button submit-button" disabled={saving} type="submit">
            <Plus size={17} aria-hidden="true" />
            Asignar
          </button>
        </form>
        {selectedSchedule ? (
          <div className="inline-summary">
            <StatusBadge tone={selectedSchedule.missing_pilots === 0 ? "ok" : "warn"}>
              {selectedSchedule.assigned_pilots}/{selectedSchedule.required_pilots}
            </StatusBadge>
            <span>{selectedSchedule.missing_pilots} piloto(s) faltante(s)</span>
          </div>
        ) : null}
      </section>

      <section className="panel">
        <div className="panel-header">
          <h2>Asignaciones actuales</h2>
          <span>{assignments.length} registros</span>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Piloto</th>
                <th>Cliente</th>
                <th>Punto</th>
                <th>Fecha</th>
                <th>Estado</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {assignments.map((assignment) => (
                <tr key={assignment.id}>
                  <td>
                    <strong>{assignment.pilot_name}</strong>
                    <small>{assignment.notes || "Sin novedades"}</small>
                  </td>
                  <td>{assignment.client_name}</td>
                  <td>{assignment.point_name}</td>
                  <td>
                    <strong>{assignment.service_date}</strong>
                    <small>{assignment.schedule_time}</small>
                  </td>
                  <td>
                    <StatusBadge tone={assignment.status === "cancelled" ? "muted" : "ok"}>{assignment.status}</StatusBadge>
                  </td>
                  <td className="row-actions">
                    <button
                      aria-label="Liberar asignacion"
                      className="icon-button ghost"
                      onClick={() => void handleDelete(assignment.id)}
                      type="button"
                    >
                      <Link2Off size={16} aria-hidden="true" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {assignments.length === 0 ? <EmptyState title="Sin asignaciones registradas" /> : null}
        </div>
      </section>
    </section>
  );
}
