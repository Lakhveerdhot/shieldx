from app.osint.collectors.base import BaseCollector
from app.osint.clients.http_client import HTTPClient
from app.osint.detectors.technology import TechnologyDetector
from app.osint.models.technology import TechnologyResult


class TechnologyCollector(BaseCollector):
    """
    Collect and identify technologies used by a web application.
    """

    def __init__(self):

        super().__init__()

        self.client = HTTPClient()
        self.detector = TechnologyDetector()

    def collect(self, target: str) -> TechnologyResult:

        result = TechnologyResult(target=target)

        try:

            if not target.startswith(("http://", "https://")):
                target = f"https://{target}"

            response = self.client.get(target)

            findings = self.detector.detect(
                headers=dict(response.headers),
                html=response.text
            )

            result.success = True

            result.target = target

            result.final_url = response.url

            result.status_code = response.status_code

            result.headers = dict(response.headers)

            result.html_length = len(response.text)

            result.server = findings["details"].get(
                "server",
                ""
            )

            result.powered_by = findings["details"].get(
                "powered_by",
                ""
            )

            result.generator = findings["details"].get(
                "generator",
                ""
            )

            result.technologies = findings.get(
                "technologies",
                []
            )

        except Exception as exception:

            result.success = False

            result.error = str(exception)

            self.logger.exception(exception)

        return result