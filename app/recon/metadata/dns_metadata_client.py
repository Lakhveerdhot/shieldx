import dns.resolver

from app.core.logging.logger import get_logger


logger = get_logger(__name__)


class DNSMetadataClient:

    def __init__(self):

        self.resolver = dns.resolver.Resolver()

        self.resolver.timeout = 3

        self.resolver.lifetime = 3

    def resolve_mx(
        self,
        hostname: str,
    ) -> list[str]:

        return self._resolve(
            hostname,
            "MX",
        )

    def resolve_txt(
        self,
        hostname: str,
    ) -> list[str]:

        try:

            answers = self.resolver.resolve(
                hostname,
                "TXT",
            )

            records = []

            for answer in answers:

                value = "".join(

                    part.decode()

                    if isinstance(
                        part,
                        bytes,
                    )

                    else str(part)

                    for part in answer.strings

                )

                records.append(value)

            return sorted(
                set(records)
            )

        except Exception:

            return []

    def resolve_ns(
        self,
        hostname: str,
    ) -> list[str]:

        return self._resolve(
            hostname,
            "NS",
        )

    def resolve_soa(
        self,
        hostname: str,
    ) -> str | None:

        try:

            answers = self.resolver.resolve(
                hostname,
                "SOA",
            )

            return (
                answers[0]
                .to_text()
            )

        except Exception:

            return None

    def _resolve(
        self,
        hostname: str,
        record_type: str,
    ) -> list[str]:

        try:

            answers = self.resolver.resolve(
                hostname,
                record_type,
            )

            return sorted(

                {

                    answer.to_text().rstrip(".")

                    for answer in answers

                }

            )

        except Exception:

            return []