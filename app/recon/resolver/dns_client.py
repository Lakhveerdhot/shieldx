import dns.resolver

from app.core.logging.logger import get_logger

from .exceptions import DNSResolutionError
from .models import DNSResolution
from app.recon.resolver.resolver import (
    DNSResolverExecutor,
)

from .exceptions import (
    map_exception,
)

logger = get_logger(__name__)


class DNSClient:

    def __init__(self):

        self.resolver = dns.resolver.Resolver(
            configure=True
        )

        self.resolver.rotate = True

        self.resolver.retry_servfail = True

        self.resolver.timeout = 3

        self.resolver.lifetime = 3

        self.executor = DNSResolverExecutor()

    def resolve(
        self,
        hostname: str,
    ) -> DNSResolution:

        result = DNSResolution(
            hostname=hostname,
        )

        jobs = {

            "ipv4": lambda: self.resolve_ipv4(
                hostname
            ),

            "ipv6": lambda: self.resolve_ipv6(
                hostname
            ),

            "cname": lambda: self.resolve_cname(
                hostname
            ),

        }

        responses = self.executor.execute(
            jobs
        )

        result.ipv4 = responses["ipv4"]

        result.ipv6 = responses["ipv6"]

        result.cname = responses["cname"]

        result.resolved = any(

            (

                result.ipv4,

                result.ipv6,

                result.cname,

            )

        )

        return result

    def resolve_ipv4(
        self,
        hostname: str,
    ) -> str | None:

        try:

            answers = self.resolver.resolve(
                hostname,
                "A",
            )

            return answers[0].to_text()

        except Exception as e:
            logger.debug(
                "%s",
                map_exception(e),
            )
            return None

    def resolve_ipv6(
        self,
        hostname: str,
    ) -> str | None:

        try:

            answers = self.resolver.resolve(
                hostname,
                "AAAA",
            )

            return answers[0].to_text()

        except Exception as e:
            logger.debug(
                "%s",
                map_exception(e),
            )
            return None

    def resolve_cname(
        self,
        hostname: str,
    ) -> str | None:

        try:

            answers = self.resolver.resolve(
                hostname,
                "CNAME",
            )

            return answers[0].target.to_text().rstrip(".")

        except Exception as e:
            logger.debug(
                "%s",
                map_exception(e),
            )
            return None