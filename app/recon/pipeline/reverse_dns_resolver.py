from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed

from app.core.logging.logger import get_logger

from app.recon.models.subdomain import Subdomain
from app.recon.resolver.reverse_dns_client import (
    ReverseDNSClient,
)


logger = get_logger(__name__)


class ReverseDNSResolver:

    def __init__(
        self,
        max_workers: int = 50,
    ):

        self.client = ReverseDNSClient()

        self.max_workers = max_workers

    def resolve(
        self,
        subdomains: list[Subdomain],
    ) -> list[Subdomain]:

        logger.info(
            "Starting Reverse DNS Resolver."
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

                if subdomain.ipv4

            }

            for future in as_completed(
                futures
            ):

                future.result()

        logger.info(
            "Reverse DNS Resolver completed."
        )

        return subdomains

    def _resolve(
        self,
        subdomain: Subdomain,
    ) -> None:

        subdomain.ptr = self.client.resolve(
            subdomain.ipv4
        )