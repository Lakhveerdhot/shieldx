import socket
import ssl

from .base import BaseClient


class SSLClient(BaseClient):

    def __init__(self):

        super().__init__()

    def get_certificate(
        self,
        hostname: str,
        port: int = 443,
    ):

        context = ssl.create_default_context()

        with socket.create_connection(
            (hostname, port),
            timeout=self.timeout,
        ) as sock:

            with context.wrap_socket(
                sock,
                server_hostname=hostname,
            ) as secure_socket:

                certificate = secure_socket.getpeercert()

                cipher = secure_socket.cipher()

                return {
                    "certificate": certificate,
                    "cipher": cipher,
                }