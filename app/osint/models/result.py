from dataclasses import dataclass

from app.osint.models.domain import DomainResult
from app.osint.models.dns import DNSResult
from app.osint.models.whois import WhoisResult
from app.osint.models.ssl import SSLResult
from app.osint.models.headers import HeadersResult
from app.osint.models.robots import RobotsResult
from app.osint.models.sitemap import SitemapResult
from app.osint.models.technology import TechnologyResult


@dataclass
class OSINTResult:

    target: str = ""

    domain: DomainResult | None = None

    dns: DNSResult | None = None

    whois: WhoisResult | None = None

    ssl: SSLResult | None = None

    headers: HeadersResult | None = None

    robots: RobotsResult | None = None

    sitemap: SitemapResult | None = None

    technology: TechnologyResult | None = None

    scan_duration: float = 0.0