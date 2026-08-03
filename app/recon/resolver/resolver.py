from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed


class DNSResolverExecutor:

    def __init__(
        self,
        max_workers: int = 3,
    ):

        self.max_workers = max_workers

    def execute(
        self,
        jobs: dict,
    ) -> dict:

        results = {}

        with ThreadPoolExecutor(
            max_workers=self.max_workers,
        ) as executor:

            futures = {

                executor.submit(func): key

                for key, func in jobs.items()

            }

            for future in as_completed(
                futures
            ):

                results[
                    futures[future]
                ] = future.result()

        return results