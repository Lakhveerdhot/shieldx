from typing import Any, Dict

from app.osint.detectors.base import BaseDetector

from app.osint.detectors.header_detector import HeaderDetector
from app.osint.detectors.html_detector import HTMLDetector
from app.osint.detectors.javascript_detector import JavaScriptDetector
from app.osint.detectors.cms_detector import CMSDetector
from app.osint.detectors.infrastructure_detector import (
    InfrastructureDetector,
)


class TechnologyDetector(BaseDetector):
    """
    Coordinates all technology detectors.
    """

    def __init__(self):

        super().__init__()

        self.header_detector = HeaderDetector()

        self.html_detector = HTMLDetector()

        self.javascript_detector = JavaScriptDetector()

        self.cms_detector = CMSDetector()

        self.infrastructure_detector = InfrastructureDetector()

    def detect(
        self,
        headers: Dict[str, str],
        html: str
    ) -> Dict[str, Any]:

        findings = {
            "technologies": [],
            "details": {}
        }

        detectors = [

            self.header_detector.detect(headers),

            self.html_detector.detect(html),

            self.javascript_detector.detect(html),

            self.cms_detector.detect(html),

            self.infrastructure_detector.detect(headers),

        ]

        for result in detectors:

            findings["technologies"].extend(
                result.get("technologies", [])
            )

            findings["details"].update(
                result.get("details", {})
            )

        findings["technologies"] = sorted(
            list(set(findings["technologies"]))
        )

        return findings