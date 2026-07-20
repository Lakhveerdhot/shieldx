from app.osint.clients import HTTPClient
from app.osint.models import HeadersResult

from .base import BaseCollector


class HeadersCollector(BaseCollector):

    def __init__(self):

        super().__init__()

        self.client = HTTPClient()

    def collect(self, target):

        result = HeadersResult()

        result.target = target

        try:

            if not target.startswith(("http://", "https://")):

                target = f"https://{target}"

            response = self.client.get(target)

            result.success = True

            result.final_url = response.url

            result.status_code = response.status_code

            result.reason = response.reason

            result.headers = dict(response.headers)

            result.cookies = response.cookies.get_dict()

            result.redirect_history = [
                item.url
                for item in response.history
            ]

            result.response_time = response.elapsed_seconds

            result.response_size = len(response.content)

            result.server = response.headers.get(
                "Server",
                ""
            )

            result.content_type = response.headers.get(
                "Content-Type",
                ""
            )

            content_length = response.headers.get(
                "Content-Length"
            )

            result.content_length = (
                int(content_length)
                if content_length
                else 0
            )

            result.encoding = (
                response.encoding or ""
            )

        except Exception as error:

            result.success = False

            result.error = str(error)

        return result