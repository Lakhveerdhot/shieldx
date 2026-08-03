from app.core.logging.logger import get_logger

from app.recon.clients import HTTPClient
from app.recon.models.subdomain import Subdomain
from app.recon.models.target import Target
from app.recon.providers.base import BaseProvider
from app.recon.utils import (
    normalize_hostname,
    is_valid_hostname,
)

logger = get_logger(__name__)


class AlienVaultProvider(BaseProvider):

    name = "AlienVault OTX"

    weight = 85

    BASE_URL = (
        "https://otx.alienvault.com/api/v1/"
        "indicators/domain"
    )

    def __init__(self):

        self.http = HTTPClient()

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        logger.info(
            "Running AlienVault provider."
        )

        response = self.http.get(

            f"{self.BASE_URL}/{target.root_domain}/passive_dns"

        )

        data = response.json()

        results = []

        discovered = set()

        for item in data.get(
            "passive_dns",
            [],
        ):

            hostname = item.get(
                "hostname",
                "",
            )

            hostname = normalize_hostname(
                hostname
            )

            if hostname.startswith("*."):

                hostname = hostname[2:]

            if not is_valid_hostname(
                hostname
            ):
                continue

            if not hostname.endswith(
                target.root_domain
            ):
                continue

            if hostname in discovered:

                continue

            discovered.add(hostname)

            results.append(

                Subdomain(

                    hostname=hostname,

                    root_domain=target.root_domain,

                    resolved=False,

                    sources=[self.name],

                    discovery_method="Passive DNS",

                    confidence=self.weight,

                )

            )

        logger.info(
            f"Found {len(results)} subdomains."
        )

        return results