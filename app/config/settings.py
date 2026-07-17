import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(slots=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "ShieldX")
    version: str = os.getenv("APP_VERSION", "0.1.0")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    scan_timeout: int = int(os.getenv("SCAN_TIMEOUT", "30"))
    database_url: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///shieldx.db"
    )


settings = Settings()