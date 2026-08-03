from dataclasses import dataclass


@dataclass(slots=True)
class DNSSECResult:

    enabled: bool = False

    dnskey: bool = False

    ds: bool = False

    rrsig: bool = False

    nsec: bool = False

    nsec3: bool = False