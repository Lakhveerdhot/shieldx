from datetime import datetime

from app.osint.clients import SSLClient
from app.osint.collectors.base import BaseCollector
from app.osint.models import SSLResult


class SSLCollector(BaseCollector):

    def __init__(self):

        super().__init__()

        self.client = SSLClient()

    def collect(self, target: str) -> SSLResult:

        result = SSLResult(
            success=False,
            target=target,
        )

        try:

            response = self.client.get_certificate(target)

            certificate = response["certificate"]

            result.subject = self._parse_name(
                certificate.get("subject", [])
            )

            result.issuer = self._parse_name(
                certificate.get("issuer", [])
            )

            result.version = certificate.get("version", 0)

            result.serial_number = certificate.get("serialNumber", "")

            result.not_before = certificate.get("notBefore", "")

            result.not_after = certificate.get("notAfter", "")

            result.subject_alt_names = [
                value
                for key, value in certificate.get("subjectAltName", [])
            ]

            result.raw_certificate = certificate

            expiry = datetime.strptime(
                result.not_after,
                "%b %d %H:%M:%S %Y %Z",
            )

            result.expired = expiry < datetime.utcnow()

            result.days_remaining = (
                expiry - datetime.utcnow()
            ).days

            result.success = True

        except Exception as error:

            result.error = str(error)

        return result
    
    @staticmethod
    def _parse_name(entries):

        parsed = {}

        for group in entries:

            for key, value in group:

                parsed[key] = value

        return parsed