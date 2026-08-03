import time

import requests
from requests.exceptions import RequestException

from app.core.logging.logger import get_logger

logger = get_logger(__name__)


class CRTSHClient:

    BASE_URL = "https://crt.sh/"
    TIMEOUT = 20
    MAX_RETRIES = 3
    RETRY_DELAY = 2

    def fetch(self, domain: str) -> list[dict]:

        logger.info(f"Querying crt.sh for {domain}")

        params = {
            "q": f"%.{domain}",
            "output": "json",
        }

        for attempt in range(1, self.MAX_RETRIES + 1):

            try:

                response = requests.get(
                    self.BASE_URL,
                    params=params,
                    timeout=self.TIMEOUT,
                    headers={
                        "User-Agent": "ShieldX/1.0"
                    },
                )

                response.raise_for_status()

                if not response.text.strip():

                    logger.warning(
                        "crt.sh returned an empty response."
                    )

                    return []

                data = response.json()

                logger.info(
                    f"Received {len(data)} certificate records."
                )

                return data

            except RequestException as e:

                logger.warning(
                    f"crt.sh attempt {attempt}/{self.MAX_RETRIES} failed: {e}"
                )

                if attempt < self.MAX_RETRIES:

                    time.sleep(self.RETRY_DELAY)

        logger.error("crt.sh is unavailable.")

        return []