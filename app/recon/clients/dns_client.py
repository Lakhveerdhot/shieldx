import socket

from app.core.logging.logger import get_logger

logger = get_logger(__name__)


class DNSClient:

    def resolve(self, hostname):

        try:

            ip = socket.gethostbyname(hostname)

            return ip

        except socket.gaierror:

            return None

    def exists(self, hostname):

        return self.resolve(hostname) is not None