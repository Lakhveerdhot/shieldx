from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed

from app.core.logging.logger import get_logger

from app.recon.cdn import CDNProvider
from app.recon.models.subdomain import Subdomain


logger = get_logger(__name__)


class CDNDetectionPipeline:

    def __init__(
        self,
        max_workers: int = 50,
    ):

        self.provider = CDNProvider()

        self.max_workers = max_workers

    def detect(
        self,
        subdomains: list[Subdomain],
    ) -> list[Subdomain]:

        logger.info(
            "Starting CDN Detection Pipeline."
        )

        with ThreadPoolExecutor(
            max_workers=self.max_workers,
        ) as executor:

            futures = {

                executor.submit(
                    self._detect,
                    subdomain,
                ): subdomain

                for subdomain in subdomains

            }

            for future in as_completed(
                futures
            ):

                future.result()

        logger.info(
            "CDN Detection completed."
        )

        return subdomains

    def _detect(
        self,
        subdomain: Subdomain,
    ) -> None:

        self.provider.detect(
            subdomain
        )