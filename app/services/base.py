from datetime import datetime, timezone
from typing import Any, Dict, Generic, List, Type, TypeVar, Union

from app.db.base_class import Base
from app.repository.base import CRUDBase as RepositoryBase
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel

ModelType = TypeVar("ModelType", bound=Base)
RepositoryType = TypeVar("RepositoryType", bound=RepositoryBase)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)
ReadSchemaType = TypeVar("ReadSchemaType", bound=BaseModel)


class Service(Generic[ModelType, CreateSchemaType, UpdateSchemaType, ReadSchemaType]):
    """
    Service object with default services.

    **Parameters**
    repository: A repository class
    read_schema: The schema for reading objects.
    """

    def __init__(
        self, repository: Type[RepositoryType], read_schema: Type[ReadSchemaType]
    ):
        self.repository = repository
        self.read_schema = read_schema

    def get(self, record_id: Any) -> ReadSchemaType:
        """
        Retrieve an entity from the repository.
        """
        db_obj = self.repository.get(record_id)
        data = jsonable_encoder(db_obj)
        result = self.read_schema(**data)

        return result

    def get_multi(self, skip: int = 0, limit: int = 100) -> List[ReadSchemaType]:
        """
        Retrieve multiple entities from the repository.
        """
        db_obj = self.repository.get_multi(skip=skip, limit=limit)
        data = jsonable_encoder(db_obj)
        result = [self.read_schema(**res) for res in data]

        return result

    def create(self, create_schema: CreateSchemaType) -> ReadSchemaType:
        """
        Create a new entity in the repository based on the provided data.

        This function is responsible for creating a new entity in the repository
        based on the provided data. It returns the newly created entity. Ensure that
        the 'create_schema' parameter matches the expected schema for creating entities
        in your repository.
        """
        db_obj: ModelType = self.__prepare_create(create_schema)
        created_entity = self.repository.create(db_obj)
        data = jsonable_encoder(created_entity)
        result = self.read_schema(**data)

        return result

    def __prepare_create(self, create_schema: CreateSchemaType) -> ModelType:
        self.__validate_create(create_schema)
        data = jsonable_encoder(create_schema)
        db_obj = self.repository.model(**data)
        db_obj.created_at = datetime.now(timezone.utc)

        return db_obj  # type: ignore

    def __validate_create(self, create_schema: CreateSchemaType) -> None:
        if not create_schema:
            raise ValueError("Create schema is not valid")

    def update(
        self, record_id: Any, update_data: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> ReadSchemaType:
        """
        Update an entity in the repository with the provided data.

        Args:
            record_id (Any): The unique identifier of the entity to update.
            update_data (Union[UpdateSchemaType, Dict[str, Any]]): Data to update the entity
                with, either as a structured schema or a dictionary.

        Returns:
            ModelType: The updated entity in the repository.
        """
        db_obj: ModelType = self.__prepare_update(record_id, update_data)
        updated_entity = self.repository.update(db_obj)
        data = jsonable_encoder(updated_entity)
        result = self.read_schema(**data)

        return result

    def __prepare_update(
        self, record_id: Any, update_data: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> ModelType:
        self.__validate_update(record_id, update_data)

        db_obj: ModelType = self.repository.get(record_id)
        obj_data = jsonable_encoder(db_obj)

        if isinstance(update_data, UpdateSchemaType):
            update_data = update_data.model_dump(exclude_unset=True)

        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])

        return db_obj

    def __validate_update(
        self, record_id: Any, update_schema: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> None:
        if not record_id:
            raise ValueError("Id is not valid")

        if not update_schema:
            raise ValueError("Update schema is not valid")

    def delete(self, record_id: Any) -> ReadSchemaType:
        """
        Delete an entity from the repository.
        """
        db_obj: ModelType = self.repository.get(record_id)
        self.__validate_delete(db_obj)
        deleted_entity = self.repository.remove(db_obj)
        data = jsonable_encoder(deleted_entity)
        result = self.read_schema(**data)

        return result

    def __validate_delete(self, db_obj: ModelType) -> None:
        if not db_obj:
            raise ValueError("Id is not valid")

    def valid_field(self, field: str) -> Any:
        """
        Get a valid field from the repository's model.

        This function attempts to retrieve the specified 'field' from the repository's model.
        If the field is found, it returns the valid field attribute. If the field does not
        exist in the model, it returns None.

        Args:
            self (object): The instance of the repository.
            field (str): The name of the field to validate.

        Returns:
            Any: The valid field attribute if found, otherwise None.
        """
        valid_field = getattr(self.repository.model, field, None)

        if not valid_field:
            raise ValueError(f"Field {field} is not valid")

        return valid_field
