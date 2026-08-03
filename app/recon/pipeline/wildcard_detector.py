from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed

from app.core.logging.logger import get_logger

from app.recon.models.subdomain import Subdomain
from app.recon.wildcard import WildcardDetector


logger = get_logger(__name__)


class WildcardPipeline:

    def __init__(
        self,
        max_workers: int = 30,
    ):

        self.detector = WildcardDetector()

        self.max_workers = max_workers

    def detect(
        self,
        subdomains: list[Subdomain],
    ) -> list[Subdomain]:

        logger.info(
            "Starting Wildcard Detection."
        )

        cache: dict[str, bool] = {}

        root_domains = {

            subdomain.root_domain

            for subdomain in subdomains

        }

        with ThreadPoolExecutor(
            max_workers=self.max_workers,
        ) as executor:

            futures = {

                executor.submit(
                    self.detector.is_wildcard,
                    root_domain,
                ): root_domain

                for root_domain in root_domains

            }

            for future in as_completed(
                futures
            ):

                root_domain = futures[
                    future
                ]

                try:

                    cache[root_domain] = (
                        future.result()
                    )

                except Exception as e:

                    logger.exception(e)

                    cache[root_domain] = False

        for subdomain in subdomains:

            subdomain.wildcard = cache.get(

                subdomain.root_domain,

                False,

            )

        logger.info(
            "Wildcard Detection completed."
        )

        return subdomains