from app.osint.clients import SocketClient
from app.osint.collectors.base import BaseCollector
from app.osint.models import DomainResult

class DomainCollector(BaseCollector):

    def __init__(self):

        super().__init__()

        self.client = SocketClient()

    def collect(self, target: str) -> DomainResult:

        result = DomainResult(
            success=False,
            target=target,
        )

        try:

            hostname = self.client.get_hostname(target)

            result.hostname = hostname

            addresses = self.client.get_addresses(hostname)

            ipv4 = set()
            ipv6 = set()

            for address in addresses:

                family = address[0]

                ip = address[4][0]

                if family == self.client.AF_INET:
                    ipv4.add(ip)

                elif family == self.client.AF_INET6:
                    ipv6.add(ip)

            result.ipv4_addresses = sorted(ipv4)
            result.ipv6_addresses = sorted(ipv6)

            result.success = True

        except Exception as error:

            result.error = str(error)

        return result