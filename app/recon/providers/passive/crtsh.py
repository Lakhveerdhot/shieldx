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


class CRTSHProvider(BaseProvider):

    name = "crt.sh"

    weight = 80

    BASE_URL = "https://crt.sh/"

    def __init__(self):

        self.http = HTTPClient()

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        logger.info(
            "Running Certificate Transparency provider."
        )

        response = self.http.get(

            self.BASE_URL,

            params={
                "q": f"%.{target.root_domain}",
                "output": "json",
            },

        )

        certificates = response.json()

        discovered = {}

        for record in certificates:

            names = record.get(
                "name_value",
                "",
            )

            for hostname in names.split("\n"):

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

                discovered[hostname] = Subdomain(

                    hostname=hostname,

                    root_domain=target.root_domain,

                    resolved=False,

                    sources=[self.name],

                    discovery_method="Certificate Transparency",

                    confidence=self.weight,

                )

        logger.info(
            f"Found {len(discovered)} subdomains."
        )

        return list(
            discovered.values()
        )