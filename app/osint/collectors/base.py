# from abc import ABC, abstractmethod

# from app.osint.models import BaseResult


# class BaseCollector(ABC):

#     @abstractmethod
#     def collect(self, target: str) -> BaseResult:
#         """Collect OSINT information for the target."""
#         raise NotImplementedError



from abc import ABC, abstractmethod

from app.core.logging.logger import get_logger
from app.osint.models import BaseResult


class BaseCollector(ABC):

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

    @abstractmethod
    def collect(self, target: str) -> BaseResult:
        pass