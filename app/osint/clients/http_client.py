import time

import requests

from .base import BaseClient


class HTTPClient(BaseClient):

    def get(self, url, **kwargs):

        start = time.perf_counter()

        response = requests.get(
            url,
            timeout=self.timeout,
            allow_redirects=True,
            **kwargs
        )

        response.elapsed_seconds = (
            time.perf_counter() - start
        )

        return response