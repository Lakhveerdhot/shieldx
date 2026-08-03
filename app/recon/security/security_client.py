import dns.exception
import dns.flags
import dns.name
import dns.resolver

from app.core.logging.logger import get_logger


logger = get_logger(__name__)


class DNSSecurityClient:

    def __init__(self):

        self.resolver = dns.resolver.Resolver()

        self.resolver.timeout = 3

        self.resolver.lifetime = 3

    def resolve_spf(
        self,
        domain: str,
    ) -> str | None:

        try:

            answers = self.resolver.resolve(
                domain,
                "TXT",
            )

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

                if value.lower().startswith(
                    "v=spf1"
                ):

                    return value

        except Exception:

            pass

        return None

    def resolve_dmarc(
        self,
        domain: str,
    ) -> str | None:

        try:

            answers = self.resolver.resolve(
                f"_dmarc.{domain}",
                "TXT",
            )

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

                if value.lower().startswith(
                    "v=dmarc1"
                ):

                    return value

        except Exception:

            pass

        return None

    def resolve_dkim(
        self,
        domain: str,
    ) -> list[str]:

        selectors = [

            "default",

            "selector",

            "selector1",

            "selector2",

            "google",

            "k1",

            "mail",

            "smtp",

        ]

        records = []

        for selector in selectors:

            try:

                answers = self.resolver.resolve(

                    f"{selector}._domainkey.{domain}",

                    "TXT",

                )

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

                    if "dkim" in value.lower():

                        records.append(

                            f"{selector}: {value}"

                        )

            except Exception:

                continue

        return records

    def resolve_caa(
        self,
        domain: str,
    ) -> list[str]:

        try:

            answers = self.resolver.resolve(
                domain,
                "CAA",
            )

            return [

                answer.to_text()

                for answer in answers

            ]

        except Exception:

            return []
