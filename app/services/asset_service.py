from app.database.models import Asset
from app.database.repositories import AssetRepository
from app.core import Validator


class AssetService:
    """
    Handles business logic related to assets.
    """

    def __init__(self, repository: AssetRepository):
        self.repository = repository

    def create_asset(
        self,
        name: str,
        target: str,
        asset_type: str,
        description: str | None = None,
    ) -> Asset:

        target = Validator.normalize_target(target)

        if asset_type.lower() == "domain":

            if not Validator.is_valid_domain(target):
                raise ValueError(
                    f"'{target}' is not a valid domain."
                )

        elif asset_type.lower() == "ip address":

            if not Validator.is_valid_ip(target):
                raise ValueError(
                    f"'{target}' is not a valid IP address."
                )

        elif asset_type.lower() == "web application":

            if not (
                Validator.is_valid_url(target)
                or Validator.is_valid_domain(target)
            ):
                raise ValueError(
                    f"'{target}' is not a valid web application target."
                )

        existing_asset = self.repository.get_by_target(target)

        if existing_asset:
            raise ValueError(
                f"Asset '{target}' already exists."
            )

        return self.repository.create(
            name=name.strip(),
            target=target,
            asset_type=asset_type.strip(),
            description=description,
        )

    def get_all_assets(self) -> list[Asset]:
        return self.repository.get_all()

    def get_asset(self, asset_id: int) -> Asset | None:
        return self.repository.get_by_id(asset_id)

    def delete_asset(self, asset_id: int) -> bool:

        asset = self.repository.get_by_id(asset_id)

        if asset is None:
            return False

        self.repository.delete(asset)

        return True