import { AlertTriangle, CalendarCheck, Clock3, Route, UserCheck } from "lucide-react";
import { useEffect, useState } from "react";
import { api } from "../../api/http";
import { EmptyState } from "../../components/EmptyState";
import { PageHeader } from "../../components/PageHeader";
import { StatCard } from "../../components/StatCard";
import { StatusBadge } from "../../components/StatusBadge";
import type { DashboardSummary } from "../../types/domain";

// DashboardPage muestra indicadores clave de la operacion.
export function DashboardPage() {
  // summary guarda el resumen calculado por el backend.
  const [summary, setSummary] = useState<DashboardSummary | null>(null);

  // loading indica si la pantalla esta consultando datos.
  const [loading, setLoading] = useState(true);

  // error conserva un mensaje cuando la API no responde.
  const [error, setError] = useState<string | null>(null);

  // loadSummary descarga indicadores y alertas.
  const loadSummary = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.dashboard();
      setSummary(data);
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "Error cargando dashboard.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void loadSummary();
  }, []);

  return (
    <section className="page-stack">
      <PageHeader
        title="Dashboard"
        subtitle="Indicadores de cobertura, demanda y disponibilidad"
        action={
          <button className="icon-button text-button" onClick={loadSummary} type="button">
            <Clock3 size={17} aria-hidden="true" />
            Actualizar
          </button>
        }
      />

      {error ? <div className="notice danger">{error}</div> : null}
      {loading ? <div className="loading-row">Cargando datos...</div> : null}

      {summary ? (
        <>
          <div className="stats-grid">
            <StatCard icon={CalendarCheck} label="Servicios hoy" tone="blue" value={summary.active_services_today} />
            <StatCard icon={UserCheck} label="Pilotos activos" tone="green" value={summary.available_pilots} />
            <StatCard icon={Clock3} label="Turnos pendientes" tone="orange" value={summary.pending_shifts} />
            <StatCard icon={Route} label="Sin cubrir" tone="red" value={summary.uncovered_points} />
          </div>

          <div className="content-grid">
            <section className="panel">
              <div className="panel-header">
                <h2>Cobertura semanal</h2>
                <StatusBadge tone={summary.weekly_assigned_pilots >= summary.weekly_required_pilots ? "ok" : "warn"}>
                  {summary.weekly_assigned_pilots}/{summary.weekly_required_pilots}
                </StatusBadge>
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
                    {summary.coverage.map((row) => (
                      <tr key={row.schedule_id}>
                        <td>{row.service_date}</td>
                        <td>{row.client_name}</td>
                        <td>{row.point_name}</td>
                        <td>
                          {row.start_time} - {row.end_time}
                        </td>
                        <td>
                          <StatusBadge tone={row.missing_pilots === 0 ? "ok" : "danger"}>
                            {row.assigned_pilots}/{row.required_pilots}
                          </StatusBadge>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
                {summary.coverage.length === 0 ? <EmptyState title="Sin turnos programados esta semana" /> : null}
              </div>
            </section>

            <section className="panel">
              <div className="panel-header">
                <h2>Alertas</h2>
                <AlertTriangle size={18} aria-hidden="true" />
              </div>
              <div className="alert-list">
                {summary.alerts.map((alert) => (
                  <div className="alert-item" key={alert.message}>
                    <span>{alert.type}</span>
                    <p>{alert.message}</p>
                  </div>
                ))}
                {summary.alerts.length === 0 ? <EmptyState title="Sin alertas de cobertura" /> : null}
              </div>
            </section>
          </div>
        </>
      ) : null}
    </section>
  );
}
