from app.osint.detectors.base import BaseDetector

from app.osint.detectors.signatures import (
    JAVASCRIPT_SIGNATURES,
)


class JavaScriptDetector(BaseDetector):
    """
    Detect JavaScript frameworks and libraries
    from HTML source code.
    """

    def detect(self, html: str):

        findings = {
            "technologies": [],
            "details": {}
        }

        if not html:
            return findings

        html = html.lower()

        for technology, patterns in JAVASCRIPT_SIGNATURES.items():

            for pattern in patterns:

                if pattern.lower() in html:

                    findings["technologies"].append(
                        technology
                    )

                    findings["details"][technology] = pattern

                    break

        return findings