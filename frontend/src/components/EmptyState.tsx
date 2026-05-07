// EmptyStateProps define el mensaje de una tabla vacia.
interface EmptyStateProps {
  // title comunica el estado principal.
  title: string;
}

// EmptyState evita que los modulos queden visualmente rotos sin datos.
export function EmptyState({ title }: EmptyStateProps) {
  return <div className="empty-state">{title}</div>;
}
