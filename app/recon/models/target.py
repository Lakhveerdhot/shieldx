from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

from .base import BaseModel
from .enums import ScopeType, TargetType


@dataclass
class Target(BaseModel):

    original_input: str

    normalized_url: str

    netloc: str

    target_type: TargetType

    scope_type: ScopeType

    scheme: str

    hostname: str

    root_domain: str

    subdomain: str | None

    port: int

    path: str

    query: str | None

    fragment: str | None

    is_ip: bool

    is_private: bool

    is_localhost: bool

    is_https: bool

    started_at: datetime = field(default_factory=datetime.utcnow)

    scan_id: str = field(default_factory=lambda: str(uuid4()))