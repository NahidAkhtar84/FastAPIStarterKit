from typing import Any, Generic, List, Type, TypeVar

# from app import schemas
from fastapi import APIRouter, Depends, status
from fastapi_restful.cbv import cbv
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.api import deps
from app.services.base import Service as BaseService

CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)
ReadSchemaType = TypeVar("ReadSchemaType", bound=BaseModel)
ServiceType = TypeVar("ServiceType", bound=BaseService)

router = APIRouter()


@cbv(router)
class BaseController(Generic[CreateSchemaType, UpdateSchemaType, ReadSchemaType]):
    """
    Controller class for managing items.

    It uses FastAPI routers to define API endpoints for creating, reading, updating,
    and deleting item.

    Args:
        db_session (Session): The database session dependency used by the controller methods.

    Attributes:
        service (ItemService): An instance of the ItemService class used for handling
        item-related operations.
    """
    def __init__(
        self, service: Type[ServiceType], db_session: Session = Depends(deps.get_db)
    ):
        self.service = service
        self.db = db_session

    def read_multi(self, skip: int = 0, limit: int = 100) -> Any:
        """
        Retrieve items.
        """
        items = self.service.get_multi(skip=skip, limit=limit)

        return items

    def create(self, create_schema: CreateSchemaType) -> Any:
        """
        Create new item.
        """
        item = self.service.create(create_schema)

        return item

    def read(self, id: Any) -> Any:
        """
        Get item by ID.
        """
        item = self.service.get(id)

        return item

    def update(self, id: Any, update_schema: UpdateSchemaType) -> Any:
        """
        Update an item.
        """
        item = self.service.update(id, update_schema)

        return item

    def delete(self, id: Any) -> None:
        """
        Delete an item.
        """
        item = self.service.delete(id)

        # TODO: log deleted item
        print(item)
