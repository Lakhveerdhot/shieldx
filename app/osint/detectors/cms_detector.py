from typing import Any, Dict

from app.osint.detectors.base import BaseDetector
from app.osint.detectors.signatures import CMS_SIGNATURES


class CMSDetector(BaseDetector):
    """
    Detect Content Management Systems (CMS)
    from HTML source.
    """

    def detect(self, html: str) -> Dict[str, Any]:

        findings = {
            "technologies": [],
            "details": {}
        }

        if not html:
            return findings

        source = html.lower()

        for technology, signatures in CMS_SIGNATURES.items():

            matched = []

            for signature in signatures:

                if signature.lower() in source:

                    matched.append(signature)

            if matched:

                findings["technologies"].append(technology)

                findings["details"][technology] = matched

        findings["technologies"] = sorted(
            list(set(findings["technologies"]))
        )

        return findings