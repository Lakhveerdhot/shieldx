from dataclasses import dataclass, field
from datetime import datetime

from .target import Target
from .subdomain import Subdomain


@dataclass
class ReconResult:

    # Phase 3.1
    target: Target

    # Phase 3.2
    subdomains: list[Subdomain] = field(default_factory=list)

    # Phase 3.3
    hosts: list = field(default_factory=list)

    # Phase 3.4
    services: list = field(default_factory=list)

    # Phase 3.5
    endpoints: list = field(default_factory=list)

    # Phase 3.8
    apis: list = field(default_factory=list)

    # Phase 3.9
    cloud_assets: list = field(default_factory=list)

    # Shared
    errors: list[str] = field(default_factory=list)

    metadata: dict = field(default_factory=dict)

    statistics: dict = field(default_factory=dict)

    started_at: datetime = field(default_factory=datetime.utcnow)

    finished_at: datetime | None = None