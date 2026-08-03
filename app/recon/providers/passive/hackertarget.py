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


class HackerTargetProvider(BaseProvider):

    name = "HackerTarget"

    weight = 90

    BASE_URL = (
        "https://api.hackertarget.com/hostsearch/"
    )

    def __init__(self):

        self.http = HTTPClient()

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        logger.info(
            "Running HackerTarget provider."
        )

        response = self.http.get(

            self.BASE_URL,

            params={
                "q": target.root_domain,
            },

        )

        results = []

        discovered = set()

        for line in response.text.splitlines():

            parts = line.split(",")

            if len(parts) != 2:

                continue

            hostname = normalize_hostname(
                parts[0]
            )

            labels = hostname.split(".")

            root_labels = target.root_domain.split(".")

            if (
                len(labels)
                >= len(root_labels) * 2
                and
                labels[-len(root_labels):]
                ==
                labels[
                    -2 * len(root_labels):
                    -len(root_labels)
                ]
            ):

                logger.debug(
                    "Ignoring malformed hostname: %s",
                    hostname,
                )

                continue
            
            if hostname.startswith("*."):

                hostname = hostname[2:]

            if not hostname.endswith(
                target.root_domain
            ):
                continue
            

            if not is_valid_hostname(
                hostname
            ):
                continue


            if hostname in discovered:

                continue

            discovered.add(hostname)

            results.append(

                Subdomain(

                    hostname=hostname,

                    root_domain=target.root_domain,

                    ipv4=parts[1].strip(),

                    resolved=True,

                    sources=[self.name],

                    discovery_method="Host Search",

                    confidence=self.weight,

                )

            )

        logger.info(
            f"Found {len(results)} subdomains."
        )

        return results