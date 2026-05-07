import type { LucideIcon } from "lucide-react";

// StatCardProps define una metrica visible del dashboard.
interface StatCardProps {
  // label nombra la metrica.
  label: string;
  // value muestra el numero principal.
  value: number | string;
  // tone cambia el color de acento.
  tone: "blue" | "green" | "orange" | "red";
  // icon renderiza un simbolo asociado.
  icon: LucideIcon;
}

// StatCard muestra una metrica compacta sin interaccion.
export function StatCard({ label, value, tone, icon: Icon }: StatCardProps) {
  return (
    <article className={`stat-card ${tone}`}>
      <div className="stat-icon">
        <Icon size={18} aria-hidden="true" />
      </div>
      <div>
        <span>{label}</span>
        <strong>{value}</strong>
      </div>
    </article>
  );
}
