from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed

from app.core.logging.logger import get_logger

logger = get_logger(__name__)


class PassivePipeline:

    def __init__(self, providers):

        self.providers = providers

    def run(self, target):

        logger.info(
            "Starting Passive Discovery Pipeline."
        )

        results = []

        with ThreadPoolExecutor(
            max_workers=len(self.providers)
        ) as executor:

            futures = {

                executor.submit(
                    provider.discover,
                    target,
                ): provider

                for provider in self.providers

            }

            for future in as_completed(futures):

                provider = futures[future]

                try:

                    data = future.result()

                    logger.info(
                        f"{provider.name}: "
                        f"{len(data)} subdomains"
                    )

                    results.extend(data)

                except Exception as e:

                    logger.exception(
                        f"{provider.name}: {e}"
                    )

        return results