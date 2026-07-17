"""
ShieldX - Enterprise Web Application Security Assessment Platform
"""

from app.config import settings
from app.core.exceptions import ConfigurationError
from app.core.logging import get_logger
from app.database import Base, engine
from app.database import Base, engine
import app.database.models

logger = get_logger("ShieldX")


def print_banner() -> None:
    print("=" * 60)
    print(settings.app_name)
    print(f"Version : {settings.version}")
    print("=" * 60)


def initialize_application() -> None:
    logger.info("Loading configuration...")

    logger.info(f"Log Level : {settings.log_level}")

    initialize_database()

    logger.info("Initializing application...")
    logger.info("ShieldX started successfully.")


def initialize_database() -> None:
    logger.info("Initializing database...")

    Base.metadata.create_all(bind=engine)

    logger.info("Database initialized successfully.")


def main() -> None:
    try:
        print_banner()
        initialize_application()

    except Exception as error:
        logger.exception(error)


if __name__ == "__main__":
    main()