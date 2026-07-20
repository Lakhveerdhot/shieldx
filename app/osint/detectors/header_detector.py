from typing import Any, Dict

from app.osint.detectors.base import BaseDetector
from app.osint.detectors.signatures import (
    SERVER_SIGNATURES,
    POWERED_BY_SIGNATURES,
)


class HeaderDetector(BaseDetector):
    """
    Detect technologies from HTTP response headers.
    """

    def detect(self, headers: Dict[str, str]) -> Dict[str, Any]:
        """
        Analyze HTTP response headers.

        Args:
            headers: HTTP response headers.

        Returns:
            Dictionary containing detected technologies and details.
        """

        findings = {
            "technologies": [],
            "details": {}
        }

        if not headers:
            return findings

        normalized_headers = {
            key.lower(): value
            for key, value in headers.items()
        }

        self._detect_server(normalized_headers, findings)
        self._detect_powered_by(normalized_headers, findings)
        self._detect_aspnet(normalized_headers, findings)

        findings["technologies"] = sorted(
            list(set(findings["technologies"]))
        )

        return findings

    def _detect_server(
        self,
        headers: Dict[str, str],
        findings: Dict[str, Any]
    ) -> None:

        server = headers.get("server")

        if not server:
            return

        findings["details"]["server"] = server

        value = server.lower()

        for technology, signatures in SERVER_SIGNATURES.items():

            if any(signature.lower() in value for signature in signatures):

                findings["technologies"].append(technology)

    def _detect_powered_by(
        self,
        headers: Dict[str, str],
        findings: Dict[str, Any]
    ) -> None:

        powered_by = headers.get("x-powered-by")

        if not powered_by:
            return

        findings["details"]["powered_by"] = powered_by

        value = powered_by.lower()

        for technology, signatures in POWERED_BY_SIGNATURES.items():

            if any(signature.lower() in value for signature in signatures):

                findings["technologies"].append(technology)

    def _detect_aspnet(
        self,
        headers: Dict[str, str],
        findings: Dict[str, Any]
    ) -> None:

        aspnet_version = headers.get("x-aspnet-version")

        if not aspnet_version:
            return

        findings["details"]["aspnet_version"] = aspnet_version

        if "ASP.NET" not in findings["technologies"]:
            findings["technologies"].append("ASP.NET")