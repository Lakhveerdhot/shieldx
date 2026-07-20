from dataclasses import dataclass


@dataclass(frozen=True)
class DNSConfig:
    """
    DNS Resolver Configuration
    """

    # Resolver Mode
    USE_SYSTEM_DNS: bool = False

    # Public DNS Servers
    NAMESERVERS: tuple[str, ...] = (
        "1.1.1.1",
        "8.8.8.8",
    )

    # Timeouts
    TIMEOUT: float = 2.0
    LIFETIME: float = 5.0

    # Retries
    RETRIES: int = 2

    # Cache
    ENABLE_CACHE: bool = True


dns_config = DNSConfig()