from dataclasses import dataclass
from dataclasses import field
from app.recon.security.dnssec import DNSSECResult
from .base import BaseModel


@dataclass(slots=True)
class Subdomain(BaseModel):

    hostname: str

    root_domain: str

    sources: list[str]

    discovery_method: str

    # -------------------------
    # DNS Resolution
    # -------------------------

    ipv4: str | None = None

    ipv6: str | None = None

    cname: str | None = None

    ptr: str | None = None

    resolved: bool = False

    # -------------------------
    # DNS Metadata
    # -------------------------

    mx: list[str] = field(
        default_factory=list
    )

    txt: list[str] = field(
        default_factory=list
    )

    ns: list[str] = field(
        default_factory=list
    )

    soa: str | None = None

    # -------------------------
    # Future Metadata
    # -------------------------

    ttl: int | None = None

    spf: str | None = None

    dmarc: str | None = None

    dkim: list[str] = field(
        default_factory=list
    )

    caa: list[str] = field(
        default_factory=list
    )

    dnssec: DNSSECResult = field(
    default_factory=DNSSECResult,
)

    wildcard: bool = False

    cdn: str | None = None

    cdn_source: str | None = None

    cdn_confidence: int = 0

    # -------------------------
    # Confidence
    # -------------------------

    confidence: int = 0

    @property
    def source(self) -> str:

        if not self.sources:

            return "Unknown"

        return ", ".join(
            sorted(self.sources)
        )

    @property
    def has_mx(self) -> bool:

        return bool(self.mx)

    @property
    def has_txt(self) -> bool:

        return bool(self.txt)

    @property
    def has_ns(self) -> bool:

        return bool(self.ns)

    @property
    def has_soa(self) -> bool:

        return self.soa is not None