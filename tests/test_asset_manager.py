from app.assets import AssetManager
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

manager = AssetManager()

try:
    manager.add_asset(
        name="OWASP Juice Shop",
        target="juice-shop.local",
        asset_type="Web Application",
        description="Practice Lab",
    )

except ValueError as error:
    print(error)

print("\nAssets\n")

for asset in manager.list_assets():
    print(asset)