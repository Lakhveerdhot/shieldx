import dns.reversename
import dns.resolver

from app.core.logging.logger import get_logger


logger = get_logger(__name__)


class ReverseDNSClient:

    def __init__(self):

        self.resolver = dns.resolver.Resolver()

        self.resolver.timeout = 3

        self.resolver.lifetime = 3

    def resolve(
        self,
        ip: str | None,
    ) -> str | None:

        if not ip:

            return None

        try:

            reverse_name = dns.reversename.from_address(
                ip
            )

            answers = self.resolver.resolve(
                reverse_name,
                "PTR",
            )

            return (
                answers[0]
                .to_text()
                .rstrip(".")
            )

        except Exception:

            return None