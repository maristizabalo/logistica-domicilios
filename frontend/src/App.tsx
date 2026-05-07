import {
  BarChart3,
  Building2,
  CalendarDays,
  ClipboardList,
  FileSpreadsheet,
  MapPin,
  UserRoundCheck,
  UsersRound,
} from "lucide-react";
import { useState } from "react";
import { AppShell, type NavigationItem } from "./components/AppShell";
import { AssignmentsPage } from "./features/assignments/AssignmentsPage";
import { ClientsPage } from "./features/clients/ClientsPage";
import { DashboardPage } from "./features/dashboard/DashboardPage";
import { PilotsPage } from "./features/pilots/PilotsPage";
import { PointsPage } from "./features/points/PointsPage";
import { ReportsPage } from "./features/reports/ReportsPage";
import { SchedulesPage } from "./features/schedules/SchedulesPage";

// ViewKey representa las pantallas disponibles del MVP.
type ViewKey = "dashboard" | "clients" | "points" | "pilots" | "schedules" | "assignments" | "reports";

// navigationItems define el menu lateral con iconos lucide.
const navigationItems: NavigationItem[] = [
  { key: "dashboard", label: "Dashboard", icon: BarChart3 },
  { key: "clients", label: "Clientes", icon: Building2 },
  { key: "points", label: "Puntos", icon: MapPin },
  { key: "pilots", label: "Pilotos", icon: UsersRound },
  { key: "schedules", label: "Programacion", icon: CalendarDays },
  { key: "assignments", label: "Asignaciones", icon: UserRoundCheck },
  { key: "reports", label: "Reportes", icon: FileSpreadsheet },
];

// App controla la pantalla activa y renderiza el modulo correspondiente.
export default function App() {
  // activeView guarda la seccion seleccionada en el menu lateral.
  const [activeView, setActiveView] = useState<ViewKey>("dashboard");

  // renderView devuelve el componente de la pantalla activa.
  const renderView = () => {
    if (activeView === "clients") return <ClientsPage />;
    if (activeView === "points") return <PointsPage />;
    if (activeView === "pilots") return <PilotsPage />;
    if (activeView === "schedules") return <SchedulesPage />;
    if (activeView === "assignments") return <AssignmentsPage />;
    if (activeView === "reports") return <ReportsPage />;
    return <DashboardPage />;
  };

  return (
    <AppShell activeKey={activeView} items={navigationItems} onNavigate={(key) => setActiveView(key as ViewKey)}>
      <div className="workspace-frame">
        <div className="workspace-title">
          <ClipboardList size={20} aria-hidden="true" />
          <span>Centro de coordinacion</span>
        </div>
        {renderView()}
      </div>
    </AppShell>
  );
}
