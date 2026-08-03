import re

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


class RapidDNSProvider(BaseProvider):

    name = "RapidDNS"

    weight = 75

    BASE_URL = "https://rapiddns.io/subdomain/"

    def __init__(self):

        self.http = HTTPClient()

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        logger.info(
            "Running RapidDNS provider."
        )

        response = self.http.get(

            f"{self.BASE_URL}{target.root_domain}",

            params={
                "full": "1",
            },

        )

        html = response.text

        pattern = (
            rf"[a-zA-Z0-9._*-]+\.{re.escape(target.root_domain)}"
        )

        hosts = set(

            re.findall(
                pattern,
                html,
            )

        )

        results = []

        for hostname in sorted(hosts):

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

            results.append(

                Subdomain(

                    hostname=hostname,

                    root_domain=target.root_domain,

                    resolved=False,

                    sources=[self.name],

                    discovery_method="RapidDNS",

                    confidence=self.weight,

                )

            )

        logger.info(
            f"Found {len(results)} subdomains."
        )

        return results