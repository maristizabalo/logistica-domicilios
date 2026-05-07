import type { ReactNode } from "react";

// PageHeaderProps define titulo y accion opcional de cada modulo.
interface PageHeaderProps {
  // title muestra el nombre del modulo.
  title: string;
  // subtitle resume el contexto operativo.
  subtitle?: string;
  // action contiene botones o filtros de la pantalla.
  action?: ReactNode;
}

// PageHeader mantiene consistencia visual entre pantallas.
export function PageHeader({ title, subtitle, action }: PageHeaderProps) {
  return (
    <header className="page-header">
      <div>
        <h1>{title}</h1>
        {subtitle ? <p>{subtitle}</p> : null}
      </div>
      {action ? <div className="page-action">{action}</div> : null}
    </header>
  );
}
