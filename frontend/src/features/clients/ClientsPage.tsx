import { Building2, Plus, Power } from "lucide-react";
import { FormEvent, useEffect, useState } from "react";
import { api } from "../../api/http";
import { EmptyState } from "../../components/EmptyState";
import { PageHeader } from "../../components/PageHeader";
import { StatusBadge } from "../../components/StatusBadge";
import type { Client } from "../../types/domain";

// ClientForm guarda los campos editables del formulario.
interface ClientForm {
  // name contiene el nombre comercial.
  name: string;
  // contact_name contiene el contacto principal.
  contact_name: string;
  // phone contiene el telefono.
  phone: string;
  // notes contiene observaciones internas.
  notes: string;
}

// initialForm define valores vacios reutilizables.
const initialForm: ClientForm = {
  name: "",
  contact_name: "",
  phone: "",
  notes: "",
};

// ClientsPage administra clientes del sistema.
export function ClientsPage() {
  // clients guarda la lista recibida desde la API.
  const [clients, setClients] = useState<Client[]>([]);

  // form guarda los datos que el usuario esta digitando.
  const [form, setForm] = useState<ClientForm>(initialForm);

  // error conserva problemas de API o validacion backend.
  const [error, setError] = useState<string | null>(null);

  // saving indica si el formulario esta enviando datos.
  const [saving, setSaving] = useState(false);

  // loadClients actualiza la tabla.
  const loadClients = async () => {
    try {
      setError(null);
      setClients(await api.clients());
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudieron cargar clientes.");
    }
  };

  useEffect(() => {
    void loadClients();
  }, []);

  // handleSubmit crea un cliente y refresca el listado.
  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    try {
      await api.createClient({ ...form, is_active: true });
      setForm(initialForm);
      await loadClients();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo crear el cliente.");
    } finally {
      setSaving(false);
    }
  };

  // handleDeactivate cambia el cliente a inactivo.
  const handleDeactivate = async (id: number) => {
    try {
      setError(null);
      await api.deactivateClient(id);
      await loadClients();
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo desactivar el cliente.");
    }
  };

  return (
    <section className="page-stack">
      <PageHeader title="Clientes" subtitle="Empresas que solicitan apoyo logistico" />
      {error ? <div className="notice danger">{error}</div> : null}

      <section className="panel">
        <div className="panel-header">
          <h2>Nuevo cliente</h2>
          <Building2 size={18} aria-hidden="true" />
        </div>
        <form className="form-grid" onSubmit={handleSubmit}>
          <label>
            Nombre
            <input
              minLength={2}
              onChange={(event) => setForm({ ...form, name: event.target.value })}
              required
              value={form.name}
            />
          </label>
          <label>
            Contacto
            <input
              minLength={2}
              onChange={(event) => setForm({ ...form, contact_name: event.target.value })}
              required
              value={form.contact_name}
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
          <span>{clients.length} registros</span>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Cliente</th>
                <th>Contacto</th>
                <th>Telefono</th>
                <th>Estado</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {clients.map((client) => (
                <tr key={client.id}>
                  <td>
                    <strong>{client.name}</strong>
                    <small>{client.notes || "Sin observaciones"}</small>
                  </td>
                  <td>{client.contact_name}</td>
                  <td>{client.phone}</td>
                  <td>
                    <StatusBadge tone={client.is_active ? "ok" : "muted"}>
                      {client.is_active ? "Activo" : "Inactivo"}
                    </StatusBadge>
                  </td>
                  <td className="row-actions">
                    <button
                      aria-label="Desactivar cliente"
                      className="icon-button ghost"
                      disabled={!client.is_active}
                      onClick={() => void handleDeactivate(client.id)}
                      type="button"
                    >
                      <Power size={16} aria-hidden="true" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {clients.length === 0 ? <EmptyState title="Sin clientes registrados" /> : null}
        </div>
      </section>
    </section>
  );
}
