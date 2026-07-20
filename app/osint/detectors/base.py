from abc import ABC, abstractmethod
from app.core.logging.logger import get_logger


class BaseDetector(ABC):
    """
    Base class for all ShieldX detectors.
    """

    def __init__(self):
        self.logger = get_logger(self.__class__.__name__)

    @abstractmethod
    def detect(self, *args, **kwargs):
        """
        Analyze collected data and return detection results.
        """
        pass