from abc import ABC, abstractmethod

from app.recon.models.target import Target
from app.recon.models.subdomain import Subdomain


class BaseProvider(ABC):

    name = "Provider"

    passive = True

    @abstractmethod
    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:
        pass