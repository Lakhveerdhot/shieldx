import dns.exception
import dns.resolver

from .base import BaseClient
from app.services import DNSManager


class DNSClient(BaseClient):

    def __init__(self):

        super().__init__()

        self.resolver = DNSManager.create_resolver()

    def resolve(self, target: str, record_type: str):

        try:

            return self.resolver.resolve(
                target,
                record_type,
            )

        except (
            dns.resolver.NoAnswer,
            dns.resolver.NXDOMAIN,
            dns.resolver.NoNameservers,
            dns.exception.Timeout,
            dns.resolver.LifetimeTimeout,
        ):

            return []

        except Exception:

            return []