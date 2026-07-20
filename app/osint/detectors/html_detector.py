from typing import Any, Dict

from bs4 import BeautifulSoup

from app.osint.detectors.base import BaseDetector
from app.osint.detectors.signatures import (
    META_GENERATOR_SIGNATURES,
    CSS_FRAMEWORK_SIGNATURES,
)


class HTMLDetector(BaseDetector):
    """
    Detect technologies from HTML source.
    """

    def detect(self, html: str) -> Dict[str, Any]:

        findings = {
            "technologies": [],
            "details": {}
        }

        if not html:
            return findings

        soup = BeautifulSoup(html, "html.parser")

        self._detect_generator(soup, findings)
        self._detect_css_frameworks(soup, findings)

        findings["technologies"] = sorted(
            list(set(findings["technologies"]))
        )

        return findings

    def _detect_generator(
        self,
        soup: BeautifulSoup,
        findings: Dict[str, Any]
    ) -> None:

        generator = soup.find(
            "meta",
            attrs={"name": lambda x: x and x.lower() == "generator"}
        )

        if not generator:
            return

        content = generator.get("content", "")

        findings["details"]["generator"] = content

        value = content.lower()

        for technology, signatures in META_GENERATOR_SIGNATURES.items():

            if any(signature.lower() in value for signature in signatures):

                findings["technologies"].append(technology)

    def _detect_css_frameworks(
        self,
        soup: BeautifulSoup,
        findings: Dict[str, Any]
    ) -> None:

        stylesheets = []

        for tag in soup.find_all("link", href=True):

            href = tag["href"]

            stylesheets.append(href)

        combined = " ".join(stylesheets).lower()

        for technology, signatures in CSS_FRAMEWORK_SIGNATURES.items():

            if any(signature.lower() in combined for signature in signatures):

                findings["technologies"].append(technology)