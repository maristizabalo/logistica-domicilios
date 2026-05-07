import type { LucideIcon } from "lucide-react";
import type { ReactNode } from "react";

// NavigationItem representa una opcion del menu lateral.
export interface NavigationItem {
  // key identifica la pantalla dentro de React.
  key: string;
  // label muestra el nombre visible de la opcion.
  label: string;
  // icon renderiza el icono de la opcion.
  icon: LucideIcon;
}

// AppShellProps define las propiedades del layout principal.
interface AppShellProps {
  // activeKey indica la pantalla seleccionada.
  activeKey: string;
  // items contiene las opciones del menu.
  items: NavigationItem[];
  // onNavigate cambia la pantalla activa.
  onNavigate: (key: string) => void;
  // children contiene la pantalla actual.
  children: ReactNode;
}

// AppShell organiza la navegacion lateral y el contenido principal.
export function AppShell({ activeKey, items, onNavigate, children }: AppShellProps) {
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand-block">
          <div className="brand-mark">RD</div>
          <div>
            <strong>Ruben Dispatch</strong>
            <span>Operacion logistica</span>
          </div>
        </div>
        <nav className="side-nav" aria-label="Navegacion principal">
          {items.map((item) => {
            // Icon guarda el componente visual de la opcion.
            const Icon = item.icon;
            return (
              <button
                className={activeKey === item.key ? "nav-button active" : "nav-button"}
                key={item.key}
                onClick={() => onNavigate(item.key)}
                type="button"
              >
                <Icon size={18} aria-hidden="true" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>
      </aside>
      <main className="content">{children}</main>
    </div>
  );
}
