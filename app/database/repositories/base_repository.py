from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """
    Generic repository providing common CRUD operations.
    """

    def __init__(self, db: Session, model: type[ModelType]):
        self.db = db
        self.model = model

    def get_all(self) -> list[ModelType]:
        statement = select(self.model)

        result = self.db.execute(statement)

        return list(result.scalars().all())

    def get_by_id(self, object_id: int) -> ModelType | None:
        statement = select(self.model).where(
            self.model.id == object_id
        )

        result = self.db.execute(statement)

        return result.scalars().first()

    def delete(self, obj: ModelType) -> None:
        self.db.delete(obj)
        self.db.commit()