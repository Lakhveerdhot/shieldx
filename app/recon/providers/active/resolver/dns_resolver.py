import socket

from app.core.logging.logger import get_logger

logger = get_logger(__name__)


class DNSResolver:

    def resolve(
        self,
        hostname: str,
    ) -> tuple[bool, str | None]:

        try:

            ip = socket.gethostbyname(
                hostname
            )

            return True, ip

        except socket.gaierror:

            return False, None

    def resolve_all(
        self,
        hostname: str,
    ) -> tuple[bool, list[str]]:

        try:

            _, _, ips = socket.gethostbyname_ex(
                hostname
            )

            return True, ips

        except socket.gaierror:

            return False, []

    def reverse_lookup(
        self,
        ip: str,
    ) -> str | None:

        try:

            host, _, _ = socket.gethostbyaddr(
                ip
            )

            return host

        except socket.herror:

            return None