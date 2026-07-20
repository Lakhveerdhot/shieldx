import whois

from .base import BaseClient


class WhoisClient(BaseClient):

    def __init__(self):

        super().__init__()

    def lookup(self, target: str):

        return whois.whois(target)