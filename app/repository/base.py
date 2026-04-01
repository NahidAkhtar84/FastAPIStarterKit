from typing import Any, Generic, List, Optional, Type, TypeVar
from sqlalchemy.orm import Session

from app.db.base_class import Base

ModelType = TypeVar("ModelType", bound=Base)


class CRUDBase(Generic[ModelType]):
    """
    CRUD object with default methods to Create, Read, Update, Delete (CRUD).

    **Parameters**

    * `model`: A SQLAlchemy model class
    """

    def __init__(self, model: Type[ModelType], db: Session | None = None):
        self.model = model
        self.db = db  # pylint: disable=C0103

    def get(self, record_id: Any) -> Optional[ModelType]:
        return self.db.query(self.model).filter(self.model.id == record_id).first()

    def get_multi(self, skip: int = 0, limit: int = 100) -> List[ModelType]:
        return self.db.query(self.model).offset(skip).limit(limit).all()

    def create(self, entity: ModelType) -> ModelType:
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)

        return entity

    def update(self, entity: ModelType) -> ModelType:
        return self.create(entity)
        # self.db.add(entity)
        # self.db.commit()
        # self.db.refresh(entity)
        # return entity

    def remove(self, record_id: Any) -> ModelType:
        obj = self.db.query(self.model).get(record_id)
        self.db.delete(obj)
        self.db.commit()

        return obj
