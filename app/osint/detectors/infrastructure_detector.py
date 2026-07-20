from typing import Any, Dict

from app.osint.detectors.base import BaseDetector
from app.osint.detectors.signatures import INFRASTRUCTURE_SIGNATURES


class InfrastructureDetector(BaseDetector):
    """
    Detect CDN, Cloud and Infrastructure
    technologies from HTTP headers.
    """

    def detect(
        self,
        headers: Dict[str, str]
    ) -> Dict[str, Any]:

        findings = {
            "technologies": [],
            "details": {}
        }

        if not headers:
            return findings

        normalized_headers = {
            key.lower(): value.lower()
            for key, value in headers.items()
        }

        header_text = " ".join(

            f"{key}: {value}"

            for key, value in normalized_headers.items()

        )

        for technology, signatures in INFRASTRUCTURE_SIGNATURES.items():

            matched = []

            for signature in signatures:

                if signature.lower() in header_text:

                    matched.append(signature)

            if matched:

                findings["technologies"].append(technology)

                findings["details"][technology] = matched

        findings["technologies"] = sorted(
            list(set(findings["technologies"]))
        )

        return findings