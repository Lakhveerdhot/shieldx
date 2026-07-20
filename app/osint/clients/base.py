from app.core import get_logger


class BaseClient:
    """
    Base class for all OSINT clients.

    Provides:
        - Logger
        - Default timeout
        - Default retry count
    """

    DEFAULT_TIMEOUT = 10
    DEFAULT_RETRIES = 3

    def __init__(self) -> None:

        self.logger = get_logger(self.__class__.__name__)

        self.timeout = self.DEFAULT_TIMEOUT

        self.retries = self.DEFAULT_RETRIES