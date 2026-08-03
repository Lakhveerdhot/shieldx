from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed

from app.core.logging.logger import get_logger

from app.recon.models.subdomain import Subdomain
from app.recon.resolver import DNSClient


logger = get_logger(__name__)


class DNSResolver:

    def __init__(
        self,
        max_workers: int = 50,
    ):

        self.client = DNSClient()

        self.max_workers = max_workers

    def resolve(
        self,
        subdomains: list[Subdomain],
    ) -> list[Subdomain]:

        logger.info(
            "Starting DNS Resolver Pipeline."
        )

        with ThreadPoolExecutor(
            max_workers=self.max_workers,
        ) as executor:

            futures = {

                executor.submit(
                    self._resolve,
                    subdomain,
                ): subdomain

                for subdomain in subdomains

            }

            for future in as_completed(
                futures
            ):

                future.result()

        logger.info(
            "DNS Resolver completed."
        )

        return subdomains

    def _resolve(
        self,
        subdomain: Subdomain,
    ) -> None:

        dns = self.client.resolve(
            subdomain.hostname
        )

        subdomain.ipv4 = dns.ipv4

        subdomain.ipv6 = dns.ipv6

        subdomain.cname = dns.cname

        subdomain.resolved = dns.resolved