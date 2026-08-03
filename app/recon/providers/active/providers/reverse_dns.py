import socket

from app.core.logging.logger import get_logger

from app.recon.models.target import Target
from app.recon.models.subdomain import Subdomain
from app.recon.providers.base import BaseProvider

logger = get_logger(__name__)


class ReverseDNSProvider(BaseProvider):

    name = "Reverse DNS"

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        logger.info(
            "Reverse DNS provider started."
        )

        #
        # This provider depends on
        # discovered IPs from previous
        # providers.
        #
        # It will be fully implemented
        # after Host Discovery.
        #

        return []