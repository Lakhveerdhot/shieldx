import socket

from .base import BaseClient


class SocketClient(BaseClient):

    AF_INET = socket.AF_INET
    AF_INET6 = socket.AF_INET6

    def __init__(self):

        super().__init__()

    def get_hostname(self, target: str):

        return socket.getfqdn(target)

    def get_addresses(self, hostname: str):

        return socket.getaddrinfo(
            hostname,
            None,
        )