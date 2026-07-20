from dataclasses import dataclass, field
from datetime import datetime
from typing import List

from .base import BaseResult


@dataclass
class SSLResult(BaseResult):

    target: str = ""

    subject: dict = field(default_factory=dict)

    issuer: dict = field(default_factory=dict)

    version: int = 0

    serial_number: str = ""

    not_before: str = ""

    not_after: str = ""

    signature_algorithm: str = ""

    public_key_algorithm: str = ""

    key_size: int = 0

    subject_alt_names: List[str] = field(default_factory=list)

    expired: bool = False

    days_remaining: int = 0

    raw_certificate: dict = field(default_factory=dict)