import { Download, FileSpreadsheet, RefreshCw } from "lucide-react";
import { FormEvent, useState } from "react";
import { API_URL, api } from "../../api/http";
import { EmptyState } from "../../components/EmptyState";
import { PageHeader } from "../../components/PageHeader";
import { StatusBadge } from "../../components/StatusBadge";
import type { WeeklyReport } from "../../types/domain";

// currentMonday devuelve el lunes de la semana actual en formato ISO.
function currentMonday(): string {
  // now representa la fecha actual del navegador.
  const now = new Date();

  // day convierte domingo en 6 y lunes en 0 para restar correctamente.
  const day = (now.getDay() + 6) % 7;
  now.setDate(now.getDate() - day);
  return now.toISOString().slice(0, 10);
}

// ReportsPage genera reportes JSON, Excel y PDF.
export function ReportsPage() {
  // weekStart guarda la fecha inicial del reporte.
  const [weekStart, setWeekStart] = useState(currentMonday());

  // report guarda el reporte recibido.
  const [report, setReport] = useState<WeeklyReport | null>(null);

  // error conserva mensajes de fallo.
  const [error, setError] = useState<string | null>(null);

  // loading indica si se esta generando el reporte.
  const [loading, setLoading] = useState(false);

  // excelUrl apunta al endpoint de descarga Excel.
  const excelUrl = `${API_URL}/reports/weekly.xlsx?week_start=${weekStart}`;

  // pdfUrl apunta al endpoint de descarga PDF.
  const pdfUrl = `${API_URL}/reports/weekly.pdf?week_start=${weekStart}`;

  // handleSubmit solicita el reporte JSON.
  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setLoading(true);
    setError(null);
    try {
      setReport(await api.weeklyReport(weekStart));
    } catch (currentError) {
      setError(currentError instanceof Error ? currentError.message : "No se pudo generar el reporte.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="page-stack">
      <PageHeader title="Reportes" subtitle="Resumen semanal exportable" />
      {error ? <div className="notice danger">{error}</div> : null}

      <section className="panel">
        <div className="panel-header">
          <h2>Semana</h2>
          <FileSpreadsheet size={18} aria-hidden="true" />
        </div>
        <form className="form-grid compact-form" onSubmit={handleSubmit}>
          <label>
            Inicio
            <input onChange={(event) => setWeekStart(event.target.value)} required type="date" value={weekStart} />
          </label>
          <button className="icon-button text-button submit-button" disabled={loading} type="submit">
            <RefreshCw size={17} aria-hidden="true" />
            Generar
          </button>
          <a className="icon-button text-button download-link" href={excelUrl}>
            <Download size={17} aria-hidden="true" />
            Excel
          </a>
          <a className="icon-button text-button download-link secondary" href={pdfUrl}>
            <Download size={17} aria-hidden="true" />
            PDF
          </a>
        </form>
      </section>

      <section className="panel">
        <div className="panel-header">
          <h2>Resultado</h2>
          {report ? <span>{report.week_start} a {report.week_end}</span> : null}
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Cliente</th>
                <th>Punto</th>
                <th>Fecha</th>
                <th>Horario</th>
                <th>Cobertura</th>
                <th>Horas</th>
              </tr>
            </thead>
            <tbody>
              {report?.rows.map((row) => (
                <tr key={`${row.point_name}-${row.service_date}-${row.start_time}`}>
                  <td>{row.client_name}</td>
                  <td>{row.point_name}</td>
                  <td>{row.service_date}</td>
                  <td>
                    {row.start_time} - {row.end_time}
                  </td>
                  <td>
                    <StatusBadge tone={row.missing_pilots === 0 ? "ok" : "danger"}>
                      {row.assigned_pilots}/{row.required_pilots}
                    </StatusBadge>
                  </td>
                  <td>{row.worked_hours}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {!report || report.rows.length === 0 ? <EmptyState title="Sin datos para mostrar" /> : null}
        </div>
      </section>
    </section>
  );
}
