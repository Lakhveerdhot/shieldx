from dataclasses import dataclass


@dataclass(slots=True)
class DNSResolution:

    hostname: str

    ipv4: str | None = None

    ipv6: str | None = None

    cname: str | None = None

    resolved: bool = False