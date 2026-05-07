import { MapPin, Plus, Power } from "lucide-react";
import { FormEvent, useEffect, useState } from "react";
import { api } from "../../api/http";
import { EmptyState } from "../../components/EmptyState";
import { PageHeader } from "../../components/PageHeader";
import { StatusBadge } from "../../components/StatusBadge";
import type { Client, OperationPoint } from "../../types/domain";

// PointForm guarda los campos editables de un punto.
interface PointForm {
  // client_id relaciona el punto con el cliente.
  client_id: string;
  // name contiene el nombre del punto.
  name: string;
  // address contiene la direccion.
  address: string;
  // notes contiene observaciones del punto.
  notes: string;
}

// initialForm define valores iniciales del formulario.
const initialForm: PointForm = {
  client_id: "",
  name: "",
  address: "",
  notes: "",
};

// PointsPage administra puntos de operacion permanentes.
export function PointsPage() {
  // points guarda los puntos recibidos.
  const [points, setPoints] = useState<OperationPoint[]>([]);

  // clients guarda clientes para el selector.
  const [clients, setClients] = useState<Client[]>([]);

  // form guarda datos del punto nuevo.
  const [form, setForm] = useState<PointForm>(initialForm);

  // error conserva mensajes de fallo.
  const [error, setError] = useState<string | null>(null);

  // saving indica envio activo.
  const [saving, setSaving] = useState(false);

  // loadData trae clientes y puntos en paralelo.
  const loadData = async () => {
    try {
      setError(null);
      const [clientRows, pointRows] = await Promise.all([api.clients(), api.points()]);
      setClients(clientRows.filter((client) => client.is_active));
      setPoints(pointRows);
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudieron cargar puntos.");
    }
  };

  useEffect(() => {
    void loadData();
  }, []);

  // handleSubmit crea un punto y refresca datos.
  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    try {
      await api.createPoint({
        client_id: Number(form.client_id),
        name: form.name,
        address: form.address,
        notes: form.notes,
        is_active: true,
      });
      setForm(initialForm);
      await loadData();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo crear el punto.");
    } finally {
      setSaving(false);
    }
  };

  // handleDeactivate desactiva un punto.
  const handleDeactivate = async (id: number) => {
    try {
      setError(null);
      await api.deactivatePoint(id);
      await loadData();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo desactivar el punto.");
    }
  };

  return (
    <section className="page-stack">
      <PageHeader title="Puntos" subtitle="Sedes y ubicaciones permanentes por cliente" />
      {error ? <div className="notice danger">{error}</div> : null}

      <section className="panel">
        <div className="panel-header">
          <h2>Nuevo punto</h2>
          <MapPin size={18} aria-hidden="true" />
        </div>
        <form className="form-grid" onSubmit={handleSubmit}>
          <label>
            Cliente
            <select
              onChange={(event) => setForm({ ...form, client_id: event.target.value })}
              required
              value={form.client_id}
            >
              <option value="">Seleccionar</option>
              {clients.map((client) => (
                <option key={client.id} value={client.id}>
                  {client.name}
                </option>
              ))}
            </select>
          </label>
          <label>
            Punto
            <input
              minLength={2}
              onChange={(event) => setForm({ ...form, name: event.target.value })}
              required
              value={form.name}
            />
          </label>
          <label>
            Direccion
            <input
              minLength={4}
              onChange={(event) => setForm({ ...form, address: event.target.value })}
              required
              value={form.address}
            />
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
          <span>{points.length} registros</span>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Punto</th>
                <th>Cliente</th>
                <th>Direccion</th>
                <th>Estado</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {points.map((point) => (
                <tr key={point.id}>
                  <td>
                    <strong>{point.name}</strong>
                    <small>{point.notes || "Sin observaciones"}</small>
                  </td>
                  <td>{point.client_name}</td>
                  <td>{point.address}</td>
                  <td>
                    <StatusBadge tone={point.is_active ? "ok" : "muted"}>
                      {point.is_active ? "Activo" : "Inactivo"}
                    </StatusBadge>
                  </td>
                  <td className="row-actions">
                    <button
                      aria-label="Desactivar punto"
                      className="icon-button ghost"
                      disabled={!point.is_active}
                      onClick={() => void handleDeactivate(point.id)}
                      type="button"
                    >
                      <Power size={16} aria-hidden="true" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {points.length === 0 ? <EmptyState title="Sin puntos registrados" /> : null}
        </div>
      </section>
    </section>
  );
}
