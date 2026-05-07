import { Bike, Plus, Power, UserRound } from "lucide-react";
import { FormEvent, useEffect, useState } from "react";
import { api } from "../../api/http";
import { EmptyState } from "../../components/EmptyState";
import { PageHeader } from "../../components/PageHeader";
import { StatusBadge } from "../../components/StatusBadge";
import type { Pilot, VehicleType } from "../../types/domain";

// PilotForm guarda los campos editables del piloto.
interface PilotForm {
  // full_name contiene el nombre completo.
  full_name: string;
  // phone contiene el contacto.
  phone: string;
  // document_number contiene el documento.
  document_number: string;
  // vehicle_type contiene el tipo de vehiculo.
  vehicle_type: VehicleType;
  // vehicle_plate contiene la placa.
  vehicle_plate: string;
  // availability contiene disponibilidad declarada.
  availability: string;
  // neighborhood contiene barrio base.
  neighborhood: string;
  // eps contiene EPS.
  eps: string;
  // arl contiene ARL.
  arl: string;
  // experience_years contiene anos de experiencia.
  experience_years: string;
  // notes contiene observaciones.
  notes: string;
}

// initialForm define valores iniciales del formulario.
const initialForm: PilotForm = {
  full_name: "",
  phone: "",
  document_number: "",
  vehicle_type: "motorcycle",
  vehicle_plate: "",
  availability: "Disponible",
  neighborhood: "",
  eps: "",
  arl: "",
  experience_years: "0",
  notes: "",
};

// vehicleLabels traduce tipos de vehiculo al texto visible.
const vehicleLabels: Record<VehicleType, string> = {
  motorcycle: "Moto",
  bicycle: "Bicicleta",
  car: "Carro",
  walker: "Caminante",
  other: "Otro",
};

// PilotsPage administra la base de domiciliarios.
export function PilotsPage() {
  // pilots guarda los registros recibidos.
  const [pilots, setPilots] = useState<Pilot[]>([]);

  // form guarda los datos digitados.
  const [form, setForm] = useState<PilotForm>(initialForm);

  // error conserva mensajes de error.
  const [error, setError] = useState<string | null>(null);

  // saving indica si se esta enviando el formulario.
  const [saving, setSaving] = useState(false);

  // loadPilots refresca la tabla.
  const loadPilots = async () => {
    try {
      setError(null);
      setPilots(await api.pilots());
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudieron cargar pilotos.");
    }
  };

  useEffect(() => {
    void loadPilots();
  }, []);

  // handleSubmit crea un piloto.
  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    try {
      await api.createPilot({
        ...form,
        experience_years: Number(form.experience_years),
        is_active: true,
      });
      setForm(initialForm);
      await loadPilots();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo crear el piloto.");
    } finally {
      setSaving(false);
    }
  };

  // handleDeactivate cambia un piloto a inactivo.
  const handleDeactivate = async (id: number) => {
    try {
      setError(null);
      await api.deactivatePilot(id);
      await loadPilots();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo desactivar el piloto.");
    }
  };

  return (
    <section className="page-stack">
      <PageHeader title="Pilotos" subtitle="Base de domiciliarios y disponibilidad" />
      {error ? <div className="notice danger">{error}</div> : null}

      <section className="panel">
        <div className="panel-header">
          <h2>Nuevo piloto</h2>
          <UserRound size={18} aria-hidden="true" />
        </div>
        <form className="form-grid" onSubmit={handleSubmit}>
          <label>
            Nombre
            <input
              minLength={3}
              onChange={(event) => setForm({ ...form, full_name: event.target.value })}
              required
              value={form.full_name}
            />
          </label>
          <label>
            Telefono
            <input
              minLength={5}
              onChange={(event) => setForm({ ...form, phone: event.target.value })}
              required
              value={form.phone}
            />
          </label>
          <label>
            Documento
            <input
              minLength={4}
              onChange={(event) => setForm({ ...form, document_number: event.target.value })}
              required
              value={form.document_number}
            />
          </label>
          <label>
            Vehiculo
            <select
              onChange={(event) => setForm({ ...form, vehicle_type: event.target.value as VehicleType })}
              value={form.vehicle_type}
            >
              {Object.entries(vehicleLabels).map(([value, label]) => (
                <option key={value} value={value}>
                  {label}
                </option>
              ))}
            </select>
          </label>
          <label>
            Placa
            <input onChange={(event) => setForm({ ...form, vehicle_plate: event.target.value })} value={form.vehicle_plate} />
          </label>
          <label>
            Barrio
            <input onChange={(event) => setForm({ ...form, neighborhood: event.target.value })} value={form.neighborhood} />
          </label>
          <label>
            EPS
            <input onChange={(event) => setForm({ ...form, eps: event.target.value })} value={form.eps} />
          </label>
          <label>
            ARL
            <input onChange={(event) => setForm({ ...form, arl: event.target.value })} value={form.arl} />
          </label>
          <label>
            Experiencia
            <input
              min={0}
              onChange={(event) => setForm({ ...form, experience_years: event.target.value })}
              type="number"
              value={form.experience_years}
            />
          </label>
          <label>
            Disponibilidad
            <input onChange={(event) => setForm({ ...form, availability: event.target.value })} value={form.availability} />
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

      <section className="panel">
        <div className="panel-header">
          <h2>Listado</h2>
          <span>{pilots.length} registros</span>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Piloto</th>
                <th>Vehiculo</th>
                <th>Disponibilidad</th>
                <th>Estado</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {pilots.map((pilot) => (
                <tr key={pilot.id}>
                  <td>
                    <strong>{pilot.full_name}</strong>
                    <small>{pilot.phone} | Doc. {pilot.document_number}</small>
                  </td>
                  <td>
                    <span className="vehicle-cell">
                      <Bike size={15} aria-hidden="true" />
                      {vehicleLabels[pilot.vehicle_type]}
                    </span>
                    <small>{pilot.vehicle_plate || "Sin placa"}</small>
                  </td>
                  <td>
                    <strong>{pilot.availability}</strong>
                    <small>{pilot.neighborhood || "Sin barrio"}</small>
                  </td>
                  <td>
                    <StatusBadge tone={pilot.is_active ? "ok" : "muted"}>
                      {pilot.is_active ? "Activo" : "Inactivo"}
                    </StatusBadge>
                  </td>
                  <td className="row-actions">
                    <button
                      aria-label="Desactivar piloto"
                      className="icon-button ghost"
                      disabled={!pilot.is_active}
                      onClick={() => void handleDeactivate(pilot.id)}
                      type="button"
                    >
                      <Power size={16} aria-hidden="true" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {pilots.length === 0 ? <EmptyState title="Sin pilotos registrados" /> : null}
        </div>
      </section>
    </section>
  );
}
