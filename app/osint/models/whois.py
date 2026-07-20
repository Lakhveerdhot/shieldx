from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from .base import BaseResult


@dataclass
class WhoisResult(BaseResult):

    target: str = ""

    domain_name: str = ""

    registrar: str = ""

    registrant: str = ""

    creation_date: Optional[datetime] = None

    expiration_date: Optional[datetime] = None

    updated_date: Optional[datetime] = None

    name_servers: List[str] = field(default_factory=list)

    status: List[str] = field(default_factory=list)

    dnssec: str = ""

    emails: List[str] = field(default_factory=list)

    abuse_contact: str = ""

    raw_data: dict = field(default_factory=dict)