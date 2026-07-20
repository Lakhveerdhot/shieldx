import dns.resolver

from app.config.dns import dns_config


class DNSManager:
    """
    Creates and manages DNS resolver instances.
    """

    @staticmethod
    def create_resolver() -> dns.resolver.Resolver:

        if dns_config.USE_SYSTEM_DNS:

            resolver = dns.resolver.Resolver()

        else:

            resolver = dns.resolver.Resolver(configure=False)

            resolver.nameservers = list(dns_config.NAMESERVERS)

        resolver.timeout = dns_config.TIMEOUT
        resolver.lifetime = dns_config.LIFETIME

        return resolver