from app.osint.clients import DNSClient
from app.osint.collectors.base import BaseCollector
from app.osint.models import DNSResult
import inspect

class DNSCollector(BaseCollector):

    RECORD_TYPES = (
        "A",
        "AAAA",
        "MX",
        "NS",
        "TXT",
        "CNAME",
    )

    def __init__(self):

        super().__init__()

        self.client = DNSClient()

    def collect(self, target: str) -> DNSResult:

        self.logger.info(f"Starting DNS collection for {target}")

        result = DNSResult(success=False)

        try:

            for record in self.RECORD_TYPES:

                try:

                    answers = self.client.resolve(
                        target,
                        record,
                    )

                    values = [str(answer) for answer in answers]

                    match record:

                        case "A":
                            result.a_records.extend(values)

                        case "AAAA":
                            result.aaaa_records.extend(values)

                        case "MX":
                            result.mx_records.extend(values)

                        case "NS":
                            result.ns_records.extend(values)

                        case "TXT":
                            result.txt_records.extend(values)

                        case "CNAME":
                            result.cname_records.extend(values)

                except Exception as error:

                    self.logger.warning(
                        f"{record} lookup failed for {target}: {error}"
                    )

            result.success = True

            self.logger.info(
                f"DNS collection completed for {target}"
            )

        except Exception as error:

            result.error = str(error)

            self.logger.error(
                f"DNS collection failed for {target}: {error}"
            )

        return result