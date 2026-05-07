"""Excepciones propias de la capa de servicios."""


class DomainError(Exception):
    """Error base para reglas del dominio logistico."""


class NotFoundError(DomainError):
    """Se lanza cuando un registro requerido no existe."""


class BusinessRuleError(DomainError):
    """Se lanza cuando una accion rompe una regla operativa."""
