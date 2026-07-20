import dns.resolver

from app.services import DNSManager

class DNSHealthChecker:

    @staticmethod
    def check() -> bool:

        try:

            resolver = DNSManager.create_resolver()

            resolver.resolve("google.com", "A")

            return True

        except Exception:

            return False