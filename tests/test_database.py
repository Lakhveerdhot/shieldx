from app.database import Base, SessionLocal, engine
from app.database.repositories import AssetRepository
from app.services import AssetService

Base.metadata.create_all(bind=engine)

with SessionLocal() as db:

    repository = AssetRepository(db)

    service = AssetService(repository)

    try:
        service.create_asset(
            name="OWASP Juice Shop",
            target="localhost:3000",
            asset_type="Web Application",
            description="Practice Target",
        )

    except ValueError as error:
        print(error)

    print("\nStored Assets\n")

    for asset in service.get_all_assets():
        print(asset)