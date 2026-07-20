from app.osint.clients import HTTPClient
from app.osint.models import RobotsResult

from .base import BaseCollector


class RobotsCollector(BaseCollector):

    def __init__(self):

        super().__init__()

        self.client = HTTPClient()

    def collect(self, target):

        result = RobotsResult()

        result.target = target

        try:

            if not target.startswith(("http://", "https://")):

                target = f"https://{target}"

            url = target.rstrip("/") + "/robots.txt"

            response = self.client.get(url)

            result.status_code = response.status_code

            result.exists = response.status_code == 200

            if result.exists:

                result.success = True

                result.raw_content = response.text

                for line in response.text.splitlines():

                    line = line.strip()

                    if line.startswith("Disallow:"):

                        result.disallow.append(
                            line.split(":", 1)[1].strip()
                        )

                    elif line.startswith("Allow:"):

                        result.allow.append(
                            line.split(":", 1)[1].strip()
                        )

                    elif line.startswith("Sitemap:"):

                        result.sitemaps.append(
                            line.split(":", 1)[1].strip()
                        )

            else:

                result.success = False

        except Exception as error:

            result.success = False

            result.error = str(error)

        return result