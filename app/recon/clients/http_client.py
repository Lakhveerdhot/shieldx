from requests.exceptions import RequestException
from requests.exceptions import Timeout

from app.core.logging.logger import get_logger

from .base import BaseClient
from .exceptions import (
    InvalidResponse,
    RequestFailed,
    RequestTimeout,
)
from .response import HTTPResponse
from .retry import RetryPolicy

logger = get_logger(__name__)


class HTTPClient(BaseClient):

    def __init__(

        self,

        retry_policy=None,

    ):

        super().__init__()

        self.retry = retry_policy or RetryPolicy()

    def get(

        self,

        url,

        **kwargs,

    ):

        kwargs.setdefault(

            "timeout",

            self.DEFAULT_TIMEOUT,

        )

        for attempt in range(

            1,

            self.retry.retries + 1,

        ):

            try:

                logger.info(

                    f"GET {url}"

                )

                response = self.session.get(

                    url,

                    **kwargs,

                )

                response.raise_for_status()

                return HTTPResponse(

                    status_code=response.status_code,

                    headers=dict(response.headers),

                    text=response.text,

                    url=response.url,

                    elapsed=response.elapsed.total_seconds(),

                )

            except Timeout as e:

                logger.warning(

                    f"Timeout {attempt}"

                )

                if attempt == self.retry.retries:

                    raise RequestTimeout(str(e))

            except RequestException as e:

                logger.warning(

                    f"Request failed {attempt}"

                )

                if attempt == self.retry.retries:

                    raise RequestFailed(str(e))

            self.retry.wait(attempt)

        raise InvalidResponse()