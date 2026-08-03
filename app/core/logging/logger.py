"""
ShieldX Logging Configuration
"""

import logging
from pathlib import Path

LOG_DIRECTORY = Path("logs")
LOG_DIRECTORY.mkdir(exist_ok=True)

LOG_FILE = LOG_DIRECTORY / "shieldx.log"

# ------------------------------------------
# Logging Configuration
# ------------------------------------------

LOG_LEVEL = logging.INFO

LOG_TO_FILE = True

LOG_TO_CONSOLE = False

LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)-8s | "
    "%(name)s | "
    "%(message)s"
)


def get_logger(
    name: str,
) -> logging.Logger:
    """
    Create and return a configured logger.
    """

    logger = logging.getLogger(name)

    if logger.handlers:

        return logger

    logger.setLevel(LOG_LEVEL)

    logger.propagate = False

    formatter = logging.Formatter(
        LOG_FORMAT
    )

    if LOG_TO_FILE:

        file_handler = logging.FileHandler(
            LOG_FILE,
            encoding="utf-8",
        )

        file_handler.setFormatter(
            formatter
        )

        logger.addHandler(
            file_handler
        )

    if LOG_TO_CONSOLE:

        console_handler = logging.StreamHandler()

        console_handler.setFormatter(
            formatter
        )

        logger.addHandler(
            console_handler
        )

    return logger