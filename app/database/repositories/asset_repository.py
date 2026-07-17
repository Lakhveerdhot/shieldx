from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import Asset

from .base_repository import BaseRepository


class AssetRepository(BaseRepository[Asset]):
    """
    Repository responsible for Asset database operations.
    """

    def __init__(self, db: Session):
        super().__init__(db, Asset)

    def create(
        self,
        name: str,
        target: str,
        asset_type: str,
        description: str | None = None,
    ) -> Asset:

        asset = Asset(
            name=name,
            target=target,
            asset_type=asset_type,
            description=description,
        )

        self.db.add(asset)

        self.db.commit()

        self.db.refresh(asset)

        return asset

    def get_by_target(
        self,
        target: str,
    ) -> Asset | None:

        statement = select(Asset).where(
            Asset.target == target
        )

        result = self.db.execute(statement)

        return result.scalars().first()