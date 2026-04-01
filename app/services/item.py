from app.models.item import Item
from app.repository.crud_item import CRUDItem as ItemRepository
from app.schemas.item import Item as ItemRead
from app.schemas.item import ItemCreate, ItemUpdate
from sqlalchemy.orm import Session

from .base import Service


class ItemService(Service[Item, ItemCreate, ItemUpdate, ItemRead]):
    """
    Service class for managing Item objects with business logic.

    This class provides high-level methods for performing CRUD (Create, Read, Update, Delete)
    operations on Item objects. It is designed to work with FastAPI models and schemas for
    Item objects.

    Args:
        db: A database session to be used by the service.

    Attributes:
        repository: An instance of ItemRepository used to interact with the database.
        read_schema: The schema for reading Item objects.
    """

    def __init__(self, db: Session | None = None):
        self.repository = ItemRepository(Item, db)
        self.read_schema = ItemRead
        super().__init__(self.repository, ItemRead)
