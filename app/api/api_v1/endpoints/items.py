from app.api import deps
from app.schemas.item import Item as ItemRead
from app.schemas.item import ItemCreate, ItemUpdate
from app.services.item import ItemService
from fastapi import APIRouter, Depends, status
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session

from typing import Any, List
from .base import BaseController

router = APIRouter()


@cbv(router)
class ItemController(BaseController[ItemCreate, ItemUpdate, ItemRead]):
    def __init__(self, db_session: Session = Depends(deps.get_db)):
        self.service = ItemService(db_session)
        self.db = db_session
        super().__init__(service=self.service)

    @router.get("/", response_model=List[ItemRead], status_code=status.HTTP_200_OK)
    def read_multi(self, skip: int = 0, limit: int = 100) -> Any:
        return super().read_multi(skip=skip, limit=limit)

    @router.post("/", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
    def create(self, create_schema: ItemCreate) -> Any:
        return super().create(create_schema=create_schema)

    @router.get("/{id}", response_model=ItemRead, status_code=status.HTTP_200_OK)
    def read(self, id: Any) -> Any:
        return super().read(id=id)

    @router.put("/{id}", response_model=ItemRead, status_code=status.HTTP_200_OK)
    def update(self, id: Any, update_schema: ItemUpdate) -> Any:
        return super().update(id=id, update_schema=update_schema)

    @router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete(self, id: Any) -> None:
        return super().delete(id=id)
