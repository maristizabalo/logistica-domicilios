import type { ReactNode } from "react";

// StatusBadgeProps define estado numerico o textual de una fila.
interface StatusBadgeProps {
  // children contiene el texto visible.
  children: ReactNode;
  // tone define el color semantico.
  tone: "ok" | "warn" | "danger" | "muted";
}

// StatusBadge pinta estados de cobertura y actividad.
export function StatusBadge({ children, tone }: StatusBadgeProps) {
  return <span className={`status-badge ${tone}`}>{children}</span>;
}
