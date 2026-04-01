from typing import Type

from app.models.item import Item
from app.repository.base import CRUDBase
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session


class CRUDItem(CRUDBase[Item]):
    def __init__(self, model: Type[Item], db: Session | None = None):
        self.model = model
        self.db = db
        super().__init__(model, db)
