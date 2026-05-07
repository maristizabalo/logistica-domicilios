import type {
  Assignment,
  AssignmentCoverage,
  Client,
  DashboardSummary,
  OperationPoint,
  Pilot,
  WeeklyReport,
  WeeklySchedule,
} from "../types/domain";

// API_URL define el origen del backend; se puede cambiar con VITE_API_URL.
export const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000/api/v1";

// RequestOptions describe los datos opcionales para cada llamada HTTP.
interface RequestOptions {
  // method indica el verbo HTTP.
  method?: "GET" | "POST" | "PATCH" | "DELETE";
  // body contiene el payload que se enviara como JSON.
  body?: unknown;
}

// request ejecuta llamadas al backend y normaliza errores de la API.
async function request<T>(path: string, options: RequestOptions = {}): Promise<T> {
  // response almacena la respuesta cruda de fetch.
  const response = await fetch(`${API_URL}${path}`, {
    method: options.method ?? "GET",
    headers: {
      "Content-Type": "application/json",
    },
    body: options.body ? JSON.stringify(options.body) : undefined,
  });

  // payload conserva el cuerpo de respuesta cuando existe.
  const payload = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error(payload?.detail ?? "No se pudo completar la operacion.");
  }
  return payload as T;
}

// queryString convierte parametros simples en una cadena URL segura.
function queryString(params: Record<string, string | number | boolean | undefined | null>): string {
  // searchParams acumula solo valores realmente enviados.
  const searchParams = new URLSearchParams();
  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== "") {
      searchParams.set(key, String(value));
    }
  });

  // result contiene la cadena final sin signo de pregunta si esta vacia.
  const result = searchParams.toString();
  return result ? `?${result}` : "";
}

// api agrupa los metodos usados por las pantallas.
export const api = {
  // dashboard obtiene indicadores principales.
  dashboard: () => request<DashboardSummary>("/dashboard/summary"),

  // clients lista clientes.
  clients: () => request<Client[]>("/clients"),

  // createClient registra un cliente.
  createClient: (body: Partial<Client>) => request<Client>("/clients", { method: "POST", body }),

  // deactivateClient desactiva un cliente.
  deactivateClient: (id: number) => request<{ message: string }>(`/clients/${id}`, { method: "DELETE" }),

  // points lista puntos.
  points: (activeOnly = false) => request<OperationPoint[]>(`/points${queryString({ active_only: activeOnly })}`),

  // createPoint registra un punto.
  createPoint: (body: Partial<OperationPoint>) => request<OperationPoint>("/points", { method: "POST", body }),

  // deactivatePoint desactiva un punto.
  deactivatePoint: (id: number) => request<{ message: string }>(`/points/${id}`, { method: "DELETE" }),

  // pilots lista pilotos.
  pilots: (activeOnly = false) => request<Pilot[]>(`/pilots${queryString({ active_only: activeOnly })}`),

  // createPilot registra un piloto.
  createPilot: (body: Partial<Pilot>) => request<Pilot>("/pilots", { method: "POST", body }),

  // deactivatePilot desactiva un piloto.
  deactivatePilot: (id: number) => request<{ message: string }>(`/pilots/${id}`, { method: "DELETE" }),

  // schedules lista turnos programados.
  schedules: (params: { start_date?: string; end_date?: string } = {}) =>
    request<WeeklySchedule[]>(`/schedules${queryString(params)}`),

  // createSchedule registra un turno.
  createSchedule: (body: Partial<WeeklySchedule>) => request<WeeklySchedule>("/schedules", { method: "POST", body }),

  // duplicateWeek reutiliza la programacion de una semana.
  duplicateWeek: (body: { source_week_start: string; target_week_start: string; template_name?: string }) =>
    request<WeeklySchedule[]>("/schedules/duplicate-week", { method: "POST", body }),

  // assignments lista asignaciones.
  assignments: () => request<Assignment[]>("/assignments"),

  // createAssignment asigna piloto a turno.
  createAssignment: (body: Partial<Assignment>) => request<Assignment>("/assignments", { method: "POST", body }),

  // deleteAssignment elimina una asignacion.
  deleteAssignment: (id: number) => request<{ message: string }>(`/assignments/${id}`, { method: "DELETE" }),

  // coverage devuelve faltantes por turno.
  coverage: () => request<AssignmentCoverage[]>("/assignments/coverage"),

  // weeklyReport obtiene reporte JSON.
  weeklyReport: (weekStart: string) => request<WeeklyReport>(`/reports/weekly${queryString({ week_start: weekStart })}`),
};
