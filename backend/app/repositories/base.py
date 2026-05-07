"""Repositorio base con operaciones CRUD comunes."""

from typing import Any, Generic, TypeVar

from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import Base


# ModelType representa cualquier modelo ORM heredado de Base.
ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    """Implementa operaciones comunes sin mezclar reglas de negocio."""

    def __init__(self, db: Session, model: type[ModelType]) -> None:
        """Recibe la sesion y el modelo que administrara el repositorio."""

        # db es la sesion de base de datos usada durante el request.
        self.db = db

        # model es la clase ORM concreta que se consulta o persiste.
        self.model = model

    def list(self, skip: int = 0, limit: int = 100) -> list[ModelType]:
        """Devuelve registros paginados del modelo."""

        return self.db.query(self.model).offset(skip).limit(limit).all()

    def get(self, record_id: int) -> ModelType | None:
        """Busca un registro por identificador."""

        return self.db.get(self.model, record_id)

    def create(self, payload: BaseModel | dict[str, Any]) -> ModelType:
        """Crea un registro usando un esquema Pydantic o diccionario."""

        # data contiene solo valores serializables que entiende SQLAlchemy.
        data = payload.model_dump() if isinstance(payload, BaseModel) else payload

        # record es la instancia ORM que sera persistida.
        record = self.model(**data)
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)
        return record

    def update(self, record: ModelType, payload: BaseModel | dict[str, Any]) -> ModelType:
        """Actualiza un registro existente con campos enviados."""

        # data omite campos no enviados para no borrar informacion por accidente.
        data = payload.model_dump(exclude_unset=True) if isinstance(payload, BaseModel) else payload
        for field_name, value in data.items():
            setattr(record, field_name, value)
        self.db.commit()
        self.db.refresh(record)
        return record

    def delete(self, record: ModelType) -> None:
        """Elimina fisicamente un registro cuando el flujo lo permite."""

        self.db.delete(record)
        self.db.commit()
