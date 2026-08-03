from app.core.logging.logger import get_logger

from app.recon.models.target import Target
from app.recon.models.subdomain import Subdomain
from app.recon.providers.base import BaseProvider

logger = get_logger(__name__)


class VirusTotalProvider(BaseProvider):

    name = "VirusTotal"

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        logger.info(
            "VirusTotal provider disabled."
        )

        return []