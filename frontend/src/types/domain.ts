// ActiveStatus representa entidades habilitadas o deshabilitadas.
export type ActiveStatus = "active" | "inactive";

// VehicleType representa los tipos de vehiculo disponibles para pilotos.
export type VehicleType = "motorcycle" | "bicycle" | "car" | "walker" | "other";

// AssignmentStatus representa el estado operativo de una asignacion.
export type AssignmentStatus = "assigned" | "confirmed" | "completed" | "cancelled";

// Client modela un cliente logistico registrado en el backend.
export interface Client {
  // id identifica el cliente en base de datos.
  id: number;
  // name guarda el nombre comercial.
  name: string;
  // contact_name guarda la persona de contacto.
  contact_name: string;
  // phone guarda el telefono principal.
  phone: string;
  // notes conserva observaciones generales.
  notes?: string | null;
  // is_active indica si el cliente esta disponible.
  is_active: boolean;
  // created_at registra la fecha de creacion.
  created_at: string;
  // updated_at registra la ultima actualizacion.
  updated_at: string;
}

// OperationPoint modela un punto operativo asociado a un cliente.
export interface OperationPoint {
  // id identifica el punto.
  id: number;
  // client_id conecta el punto con su cliente.
  client_id: number;
  // client_name permite mostrar el cliente sin otra consulta.
  client_name?: string | null;
  // name guarda el nombre del punto.
  name: string;
  // address guarda la direccion.
  address: string;
  // notes conserva instrucciones del punto.
  notes?: string | null;
  // is_active indica si se puede programar.
  is_active: boolean;
  // created_at registra la fecha de creacion.
  created_at: string;
  // updated_at registra la ultima actualizacion.
  updated_at: string;
}

// Pilot modela un domiciliario disponible para turnos.
export interface Pilot {
  // id identifica el piloto.
  id: number;
  // full_name guarda el nombre completo.
  full_name: string;
  // phone guarda el contacto principal.
  phone: string;
  // document_number guarda el documento legal.
  document_number: string;
  // vehicle_type clasifica el vehiculo.
  vehicle_type: VehicleType;
  // vehicle_plate guarda la placa si aplica.
  vehicle_plate?: string | null;
  // availability describe disponibilidad.
  availability: string;
  // neighborhood guarda el barrio base.
  neighborhood?: string | null;
  // eps registra la EPS.
  eps?: string | null;
  // arl registra la ARL.
  arl?: string | null;
  // experience_years guarda anos de experiencia.
  experience_years: number;
  // photo_url guarda una URL de foto opcional.
  photo_url?: string | null;
  // notes conserva observaciones internas.
  notes?: string | null;
  // is_active indica si puede asignarse.
  is_active: boolean;
  // created_at registra la fecha de creacion.
  created_at: string;
  // updated_at registra la ultima actualizacion.
  updated_at: string;
}

// WeeklySchedule modela un turno requerido en un punto.
export interface WeeklySchedule {
  // id identifica el turno.
  id: number;
  // point_id conecta el turno con el punto.
  point_id: number;
  // point_name facilita mostrar el punto.
  point_name?: string | null;
  // client_name facilita mostrar el cliente.
  client_name?: string | null;
  // service_date indica la fecha del servicio.
  service_date: string;
  // start_time indica hora de inicio.
  start_time: string;
  // end_time indica hora de fin.
  end_time: string;
  // required_pilots indica pilotos requeridos.
  required_pilots: number;
  // assigned_pilots indica pilotos asignados.
  assigned_pilots: number;
  // missing_pilots indica pilotos faltantes.
  missing_pilots: number;
  // template_name etiqueta plantillas reutilizables.
  template_name?: string | null;
  // notes conserva instrucciones.
  notes?: string | null;
  // created_at registra la fecha de creacion.
  created_at: string;
  // updated_at registra la ultima actualizacion.
  updated_at: string;
}

// Assignment modela un piloto asignado a un turno.
export interface Assignment {
  // id identifica la asignacion.
  id: number;
  // schedule_id conecta con el turno.
  schedule_id: number;
  // pilot_id conecta con el piloto.
  pilot_id: number;
  // status indica estado operativo.
  status: AssignmentStatus;
  // notes conserva novedades.
  notes?: string | null;
  // created_at registra creacion.
  created_at: string;
  // updated_at registra actualizacion.
  updated_at: string;
  // pilot_name facilita lectura del listado.
  pilot_name?: string | null;
  // point_name muestra el punto asignado.
  point_name?: string | null;
  // client_name muestra el cliente.
  client_name?: string | null;
  // service_date muestra la fecha del turno.
  service_date?: string | null;
  // schedule_time muestra el horario del turno.
  schedule_time?: string | null;
}

// AssignmentCoverage resume la cobertura de un turno.
export interface AssignmentCoverage {
  // schedule_id identifica el turno evaluado.
  schedule_id: number;
  // point_name indica el punto.
  point_name: string;
  // client_name indica el cliente.
  client_name: string;
  // service_date indica la fecha.
  service_date: string;
  // start_time indica hora de inicio.
  start_time: string;
  // end_time indica hora de fin.
  end_time: string;
  // required_pilots indica demanda.
  required_pilots: number;
  // assigned_pilots indica cobertura.
  assigned_pilots: number;
  // missing_pilots indica faltante.
  missing_pilots: number;
}

// DashboardSummary contiene indicadores principales del panel.
export interface DashboardSummary {
  // active_services_today cuenta servicios de hoy.
  active_services_today: number;
  // available_pilots cuenta pilotos activos.
  available_pilots: number;
  // pending_shifts cuenta turnos con faltantes.
  pending_shifts: number;
  // uncovered_points cuenta turnos sin cubrir.
  uncovered_points: number;
  // weekly_required_pilots suma demanda semanal.
  weekly_required_pilots: number;
  // weekly_assigned_pilots suma asignaciones semanales.
  weekly_assigned_pilots: number;
  // alerts lista alertas operativas.
  alerts: Array<{ type: string; message: string }>;
  // coverage lista cobertura por turno.
  coverage: AssignmentCoverage[];
}

// WeeklyReportRow representa una fila de reporte semanal.
export interface WeeklyReportRow {
  // client_name indica cliente.
  client_name: string;
  // point_name indica punto.
  point_name: string;
  // service_date indica fecha.
  service_date: string;
  // start_time indica inicio.
  start_time: string;
  // end_time indica fin.
  end_time: string;
  // required_pilots indica pilotos solicitados.
  required_pilots: number;
  // assigned_pilots indica pilotos asignados.
  assigned_pilots: number;
  // missing_pilots indica faltantes.
  missing_pilots: number;
  // worked_hours estima horas trabajadas.
  worked_hours: number;
}

// WeeklyReport representa el reporte semanal completo.
export interface WeeklyReport {
  // week_start indica inicio de semana.
  week_start: string;
  // week_end indica fin de semana.
  week_end: string;
  // rows contiene el detalle.
  rows: WeeklyReportRow[];
}
