from app.database.repositories import AssetRepository
from app.database.session import SessionLocal
from app.services import AssetService


class AssetManager:
    """
    High-level interface for managing assets.
    """

    def add_asset(
        self,
        name: str,
        target: str,
        asset_type: str,
        description: str | None = None,
    ):
        with SessionLocal() as db:

            repository = AssetRepository(db)

            service = AssetService(repository)

            return service.create_asset(
                name=name,
                target=target,
                asset_type=asset_type,
                description=description,
            )

    def list_assets(self):
        with SessionLocal() as db:

            repository = AssetRepository(db)

            service = AssetService(repository)

            return service.get_all_assets()

    def get_asset(self, asset_id: int):
        with SessionLocal() as db:

            repository = AssetRepository(db)

            service = AssetService(repository)

            return service.get_asset(asset_id)

    def delete_asset(self, asset_id: int):
        with SessionLocal() as db:

            repository = AssetRepository(db)

            service = AssetService(repository)

            return service.delete_asset(asset_id)