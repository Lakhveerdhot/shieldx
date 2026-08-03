from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed

from app.core.logging.logger import get_logger

from app.recon.metadata.dns_metadata_client import (
    DNSMetadataClient,
)
from app.recon.models.subdomain import (
    Subdomain,
)


logger = get_logger(__name__)


class DNSMetadataPipeline:

    def __init__(
        self,
        max_workers: int = 50,
    ):

        self.client = DNSMetadataClient()

        self.max_workers = max_workers

    def collect(
        self,
        subdomains: list[Subdomain],
    ) -> list[Subdomain]:

        logger.info(
            "Starting DNS Metadata Pipeline."
        )

        with ThreadPoolExecutor(
            max_workers=self.max_workers,
        ) as executor:

            futures = {

                executor.submit(
                    self._collect,
                    subdomain,
                ): subdomain

                for subdomain in subdomains

            }

            for future in as_completed(
                futures
            ):

                future.result()

        logger.info(
            "DNS Metadata collection completed."
        )

        return subdomains

    def _collect(
        self,
        subdomain: Subdomain,
    ) -> None:

        subdomain.mx = (
            self.client.resolve_mx(
                subdomain.hostname
            )
        )

        subdomain.txt = (
            self.client.resolve_txt(
                subdomain.hostname
            )
        )

        subdomain.ns = (
            self.client.resolve_ns(
                subdomain.hostname
            )
        )

        subdomain.soa = (
            self.client.resolve_soa(
                subdomain.hostname
            )
        )